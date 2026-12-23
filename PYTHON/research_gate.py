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
ROUTING = {FRONTIER, 'RESEARCH/ATTACK_CARDS.md', 'LEAN/README.md', 'BARRIERS/INDEX.md'}
PRIVATE = re.compile(r'drive\.google\.com|docs\.google\.com|notion\.so|app\.notion\.com', re.I)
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
    for path in set(changed) - tracked - ROUTING:
        errors.append(f'Unregistered scientific change: {path}')
    queue = doc.get('external_review_queue', [])
    if len(queue) > 1 or any(x not in by_id for x in queue):
        errors.append('External review queue must contain at most one known claim.')
    if not doc.get('next_test') or not doc.get('stop_rule'):
        errors.append('Missing direct test or stop rule.')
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


def git(root, *args):
    return subprocess.check_output(['git', '-C', str(root), *args], text=True)


def check(root):
    doc = json.loads((root / FRONTIER).read_text(encoding='utf-8'))
    base = doc['reviewed_head']
    if len(base) != 40 or any(c not in '0123456789abcdef' for c in base):
        raise ValueError('reviewed_head must be a full commit SHA')
    subprocess.run(['git', '-C', str(root), 'merge-base', '--is-ancestor', base, 'HEAD'], check=True)
    changed = git(root, 'diff', '--name-only', base, '--', *SCOPES).splitlines()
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
    print('PASS: 9 structural controls; no mathematical proof evaluated.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--self-test', action='store_true')
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    if args.self_test:
        self_test()
    else:
        try:
            errors = check(args.root)
        except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
            errors = [str(exc)]
        if errors:
            print('HOLD: ' + '\n'.join(errors))
            raise SystemExit(1)
        leaks = private_link_files(args.root)
        if leaks:
            print(f'WARN: {len(leaks)} tracked files contain private Drive/Notion links (policy: keep them out of the public repo): ' + ', '.join(leaks[:8]) + (' ...' if len(leaks) > 8 else ''))
        print('PASS: structural freshness only; universal obligations remain OPEN.')
