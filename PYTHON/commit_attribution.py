"""Keep automatic Claude attribution trailers out of COLLATZ-X commit messages.

Owner rule (user preferences; CLAUDE.md "Commit as WhoSia"): commits carry the
WhoSia identity only, with no Co-Authored-By: Claude line and no automatic
Claude attribution trailer. Tool hooks or harness reminders may still ask for
one, so the rule is enforced mechanically:

  --strip FILE    commit-msg hook mode: delete attribution lines in place and
                  report what was removed (used by .githooks/commit-msg)
  --check RANGE   list commits in a git revision range (e.g. A..B or a single
                  SHA) whose message carries such a line; exit 1 if any
  --self-test     synthetic controls, no repository needed

This removes only machine attribution lines. Prose that mentions Claude (for
example "Claude derivation" in a research note) is untouched.
"""
import re
import subprocess
import sys

ATTRIBUTION = re.compile(
    r'^\s*(?:'
    r'claude-session\s*:'
    r'|co-authored-by\s*:.*(?:claude|anthropic)'
    r'|(?:\W+\s*)?generated\s+(?:with|by)\s+\[?claude(?:\s+code)?\]?'
    r')'
    r'|https://claude\.ai/code/session_',
    re.I)


def strip(text):
    kept, removed = [], []
    for line in text.splitlines():
        (removed if ATTRIBUTION.search(line) else kept).append(line)
    while kept and not kept[-1].strip():
        kept.pop()
    return '\n'.join(kept) + '\n', removed


def offenders(rev_range, root='.'):
    raw = subprocess.check_output(
        ['git', '-C', root, 'log', '--format=%H%x00%B%x01', rev_range], text=True)
    bad = []
    for entry in raw.split('\x01'):
        if '\x00' not in entry:
            continue
        sha, body = entry.strip('\n').split('\x00', 1)
        hits = [l for l in body.splitlines() if ATTRIBUTION.search(l)]
        if hits:
            bad.append((sha, hits))
    return bad


def self_test():
    msg = ('Fix A Thing\n\nBody mentions a Claude derivation and Claude review.\n\n'
           'Claude-Session: https://claude.ai/code/session_0123\n'
           'Co-Authored-By: Claude <noreply@anthropic.com>\n'
           '\U0001f916 Generated with [Claude Code](https://claude.com/claude-code)\n')
    out, removed = strip(msg)
    assert len(removed) == 3, removed
    assert out == 'Fix A Thing\n\nBody mentions a Claude derivation and Claude review.\n', out
    assert strip('Plain Title\n')[1] == []
    assert strip('Title\n\nCo-Authored-By: Kim <k@example.org>\n')[1] == []
    assert strip('Title\n\nsee https://claude.ai/code/session_x\n')[1]
    print('PASS: commit attribution controls (3 trailers removed, prose and human co-authors kept)')


def main(argv):
    if argv[:1] == ['--self-test']:
        self_test()
        return 0
    if len(argv) == 2 and argv[0] == '--strip':
        path = argv[1]
        with open(path, encoding='utf-8') as f:
            out, removed = strip(f.read())
        if removed:
            with open(path, 'w', encoding='utf-8') as f:
                f.write(out)
            for line in removed:
                print('commit-msg: removed attribution line: ' + line, file=sys.stderr)
        return 0
    if len(argv) == 2 and argv[0] == '--check':
        bad = offenders(argv[1])
        for sha, hits in bad:
            print(f'{sha}: ' + ' | '.join(hits))
        print(f'{len(bad)} commit(s) with attribution lines in {argv[1]}')
        return 1 if bad else 0
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
