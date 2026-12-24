"""Read-only frontier freshness and claim-status gate; not a proof checker."""
import argparse
import copy
import hashlib
import json
import re
import subprocess
from pathlib import Path, PurePosixPath

FRONTIER = 'RESEARCH/ACTIVE_FRONTIER.json'
SCOPES = ('RESEARCH', 'BARRIERS', 'THEORY', 'LEAN')
ROUTING = {FRONTIER, 'RESEARCH/ATTACK_CARDS.md', 'LEAN/README.md', 'BARRIERS/INDEX.md',
           'RESEARCH/STRATEGY_MAP.md'}
PRIVATE = re.compile(r'drive\.google\.com|docs\.google\.com|notion\.so|app\.notion\.com', re.I)
PRIVATE_URL = (r'https?://(?:drive\.google\.com|docs\.google\.com|(?:www\.)?notion\.so|app\.notion\.com)'
               r'[^\s)\]>,;]*')


def redact(text):
    """Canonical private-link redaction. A change equal to redact(base) is a
    custody edit, not a scientific change."""
    kind = lambda u: 'private Notion study note' if 'notion' in u else 'private Drive copy'
    text = re.sub(r'\[([^\]]+)\]\((' + PRIVATE_URL + r')\)',
                  lambda m: m.group(1) + ' (' + kind(m.group(2)) + ')', text)
    return re.sub(PRIVATE_URL, lambda m: '[' + kind(m.group(0)) + ']', text)


AUDIT_STATUS = {'OPEN', 'PARTIAL', 'ANSWERED', 'DECLINED'}
STATUS = {'OPEN', 'CONDITIONAL', 'BARRIER', 'COMPUTATIONAL',
          'PROVED (unrefereed derivation)', 'PROVED (Lean-checked)'}


def blob(data):
    return hashlib.sha1(f'blob {len(data)}\0'.encode() + data).hexdigest()


def validate(doc, read, changed=()):
    errors = []
    if doc.get('goals') != {'divergence': 'OPEN', 'nontrivial_cycles': 'OPEN'}:
        errors.append('Universal claim promotion requires a separate proof review.')
    claims = doc['claims']
    ids = [c['id'] for c in claims]
    if len(ids) != len(set(ids)):
        errors.append('Duplicate claim IDs.')
    by_id = {c['id']: c for c in claims}
    tracked = set()
    for c in claims:
        label, path, state = c['id'], c['path'], c['status']
        tracked.add(path)
        p = PurePosixPath(path)
        if p.is_absolute() or '..' in p.parts or not p.parts or p.parts[0] not in SCOPES:
            errors.append(f'{label}: invalid artifact path')
            continue
        try:
            if blob(read(path)) != c['blob']:
                errors.append(f'{label}: stale artifact pin')
        except OSError:
            errors.append(f'{label}: missing artifact')
        if state not in STATUS or not c.get('scope') or not c.get('review'):
            errors.append(f'{label}: missing scope/review or invalid status')
        deps = c.get('depends', [])
        if state == 'CONDITIONAL' and not deps:
            errors.append(f'{label}: missing conditional dependency')
        for dep in deps:
            if dep not in by_id:
                errors.append(f'{label}: unknown dependency {dep}')
            elif state.startswith('PROVED') and not by_id[dep]['status'].startswith('PROVED'):
                errors.append(f'{label}: unclosed dependency {dep}')
        if state == 'PROVED (Lean-checked)' and not c.get('kernel_receipt'):
            errors.append(f'{label}: no kernel receipt')
    custody = set()
    for i, c in enumerate(doc.get('custody', [])):
        path, pin = c.get('path', ''), c.get('blob', '')
        if not path or not pin or not c.get('note'):
            errors.append(f'custody[{i}]: needs path, blob and note')
            continue
        try:
            current = blob(read(path))
        except OSError:
            current = 'deleted'
        if current != pin:
            errors.append(f'custody[{i}]: stale custody pin {path}')
        else:
            custody.add(path)
    for path in set(changed) - tracked - ROUTING - custody:
        errors.append(f'Unregistered scientific change: {path}')
    queue = doc.get('external_review_queue', [])
    if len(queue) > 1 or any(x not in by_id for x in queue):
        errors.append('External review queue must contain at most one known claim.')
    if not doc.get('next_test') or not doc.get('stop_rule'):
        errors.append('Missing direct test or stop rule.')
    for i, a in enumerate(doc.get('incoming_audits', [])):
        st = a.get('status')
        if not a.get('file') or not a.get('received'):
            errors.append(f'incoming_audits[{i}]: needs file and received')
        if st not in AUDIT_STATUS:
            errors.append(f'incoming_audits[{i}]: invalid status')
        elif st in ('ANSWERED', 'PARTIAL') and not re.fullmatch(r'[0-9a-f]{40}', a.get('answered_in', '')):
            errors.append(f'incoming_audits[{i}]: {st} needs answered_in')
    return sorted(errors)


def private_link_files(root):
    out = []
    for p in git(root, 'ls-files').splitlines():
        if p.endswith(('.md', '.json', '.txt', '.py')) and p != 'PYTHON/research_gate.py':
            try:
                if PRIVATE.search((root / p).read_text(encoding='utf-8', errors='ignore')):
                    out.append(p)
            except OSError:
                pass
    return out


def redaction_only(root, base, path):
    try:
        old = subprocess.check_output(['git', '-C', str(root), 'show', f'{base}:{path}'],
                                      text=True, stderr=subprocess.DEVNULL)
        new = (root / path).read_text(encoding='utf-8')
    except (OSError, subprocess.CalledProcessError, UnicodeDecodeError):
        return False
    return old != new and redact(old) == new


def git(root, *args):
    return subprocess.check_output(['git', '-C', str(root), *args], text=True)


def check(root):
    doc = json.loads((root / FRONTIER).read_text(encoding='utf-8'))
    base = doc['reviewed_head']
    if len(base) != 40 or any(c not in '0123456789abcdef' for c in base):
        raise ValueError('reviewed_head must be a full commit SHA')
    subprocess.run(['git', '-C', str(root), 'merge-base', '--is-ancestor', base, 'HEAD'], check=True)
    changed = git(root, 'diff', '--name-only', base, '--', *SCOPES).splitlines()
    changed = [p for p in changed if not redaction_only(root, base, p)]
    changed += git(root, 'ls-files', '--others', '--exclude-standard', '--', *SCOPES).splitlines()
    errors = validate(doc, lambda p: (root / p).read_bytes(), changed)
    return sorted(errors)


def self_test():
    path = 'RESEARCH/a.md'
    data = b'proof draft\n'
    doc = {'goals': {'divergence': 'OPEN', 'nontrivial_cycles': 'OPEN'},
           'claims': [{'id': 'a', 'path': path, 'blob': blob(data),
                       'status': 'OPEN', 'scope': 'fixture', 'review': 'pending'}],
           'external_review_queue': ['a'], 'next_test': 'test', 'stop_rule': 'stop'}
    read = lambda _: data
    assert not validate(doc, read, [path, FRONTIER])
    assert 'a: stale artifact pin' in validate(doc, lambda _: b'changed')
    assert 'Unregistered scientific change: THEORY/new.md' in validate(doc, read, ['THEORY/new.md'])
    assert not validate(doc, read, ['RESEARCH/STRATEGY_MAP.md'])
    assert 'Unregistered scientific change: RESEARCH/STRATEGY_MAPS.md' in validate(doc, read, ['RESEARCH/STRATEGY_MAPS.md'])
    q = copy.deepcopy(doc); q['claims'].append(copy.deepcopy(q['claims'][0]))
    assert 'Duplicate claim IDs.' in validate(q, read)
    q = copy.deepcopy(doc); q['claims'][0]['status'] = 'CONDITIONAL'
    assert 'a: missing conditional dependency' in validate(q, read)
    q = copy.deepcopy(doc); q['claims'][0]['status'] = 'PROVED (Lean-checked)'
    assert 'a: no kernel receipt' in validate(q, read)
    q = copy.deepcopy(doc); q['external_review_queue'] = ['a', 'a']
    assert validate(q, read)
    q = copy.deepcopy(doc); q['goals']['divergence'] = 'PROVED'
    assert validate(q, read)
    q = copy.deepcopy(doc); q['claims'].append({'id': 'b', 'path': path, 'blob': blob(data), 'status': 'PROVED (unrefereed derivation)', 'scope': 'fixture', 'review': 'pending', 'depends': ['a']})
    assert 'b: unclosed dependency a' in validate(q, read)
    assert PRIVATE.search('note https://app.notion.com/p/abc') and PRIVATE.search('https://drive.google.com/file/d/x/view')
    assert not PRIVATE.search('https://rstation.ai/problems/collatz/papers/343/v1 and arXiv:2611.39424')
    assert redact('[Report 07](https://drive.google.com/open?id=X) checked') == 'Report 07 (private Drive copy) checked'
    assert redact('note https://app.notion.com/p/42ab .') == 'note [private Notion study note] .'
    q = copy.deepcopy(doc); q['incoming_audits'] = [{'file': 'x_gpt.md', 'received': '2026-12-23', 'status': 'ANSWERED'}]
    assert 'incoming_audits[0]: ANSWERED needs answered_in' in validate(q, read)
    q['incoming_audits'][0]['answered_in'] = 'a' * 40
    assert not validate(q, read)
    q['incoming_audits'][0]['status'] = 'LOST'
    assert 'incoming_audits[0]: invalid status' in validate(q, read)
    q = copy.deepcopy(doc); q['custody'] = [{'path': 'RESEARCH/ledger.txt', 'blob': 'deleted', 'note': 'retired'}]
    gone = lambda p: data if p == path else (_ for _ in ()).throw(OSError(p))
    assert not validate(q, gone, ['RESEARCH/ledger.txt'])
    assert 'custody[0]: stale custody pin RESEARCH/ledger.txt' in validate(q, read, ['RESEARCH/ledger.txt'])
    q['custody'] = [{'path': 'RESEARCH/ptr.md', 'blob': blob(b'old'), 'note': 'pointer'}]
    assert 'custody[0]: stale custody pin RESEARCH/ptr.md' in validate(q, read, ['RESEARCH/ptr.md'])
    q['custody'] = [{'path': 'RESEARCH/ptr.md', 'blob': blob(data)}]
    assert 'custody[0]: needs path, blob and note' in validate(q, read, ['RESEARCH/ptr.md'])
    print('PASS: 22 structural controls; no mathematical proof evaluated.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--self-test', action='store_true')
    parser.add_argument('--links', action='store_true', help='private-link check only (used by CI)')
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    if args.self_test:
        self_test()
    elif args.links:
        leaks = private_link_files(args.root)
        print(f'{"HOLD" if leaks else "PASS"}: {len(leaks)} tracked files with private Drive/Notion links' + (': ' + ', '.join(leaks) if leaks else ''))
        raise SystemExit(1 if leaks else 0)
    else:
        try:
            errors = check(args.root)
        except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
            errors = [str(exc)]
        leaks = private_link_files(args.root)
        if leaks:
            errors.append(f'{len(leaks)} tracked files contain private Drive/Notion links (keep them out of the public repo): ' + ', '.join(leaks))
        if errors:
            print('HOLD: ' + '\n'.join(errors))
            raise SystemExit(1)
        print('PASS: structural freshness only; universal obligations remain OPEN.')
