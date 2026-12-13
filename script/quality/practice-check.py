"""Check the role guide, its links and translated media in a GitBook source tree."""
import argparse
import hashlib
import pathlib
import posixpath
import re
import subprocess
import json
from datetime import date, timedelta


def git(*args):
    return subprocess.check_output(['git', *args], text=True)


def check(language, ref=None, tools=None):
    if ref:
        files = set(git('ls-tree', '-r', '--name-only', ref, 'public_docs').splitlines())
    else:
        files = set(git('ls-files', '--cached', 'public_docs').splitlines())

    def read(name):
        return git('show', ref + ':' + name) if ref else pathlib.Path(name).read_text()

    def require(ok, message):
        if not ok:
            raise ValueError(f'{language} {message}')

    root = 'public_docs/'
    guide = root + 'practice/'
    summary = read(root + 'SUMMARY.md')
    pages = {guide + f: read(guide + f) for f in ('README.md', 'first-invoice.md', '50-cases.md')}
    pages[root + 'README.md'] = read(root + 'README.md')
    po = next(f for f in files if re.search(r'/end-user-section/purchase-order-matching(?:/README)?\.md$', f) and f[len(root):] in summary)
    pages[po] = read(po)
    for path, body in pages.items():
        name = path[len(root):]
        require('](' + name + ')' in summary, 'unlisted ' + name)
        require('broken-reference' not in body, 'placeholder in ' + name)
        if path.startswith(guide) or path == root + 'README.md':
            for raw in re.findall(r'\]\(([^)]+)\)|<img src="([^"]+)"', body):
                href = ''.join(raw)
                if href.startswith(('https:', 'http:', 'mailto:', '#')):
                    continue
                dest, _, anchor = href.partition('#')
                file = posixpath.normpath(posixpath.join(posixpath.dirname(path), dest))
                if file + '/README.md' in files:
                    file += '/README.md'
                require(file in files, f'{name} missing {href}')
                if anchor and file.startswith(guide):
                    require(f'id="{anchor}"' in pages[file], f'{name} missing #{anchor}')
    for suffix in ('mp4', 'html'):
        require(f'po-matching-customer/v4/{language}.{suffix}' in pages[po], 'video ' + suffix)
    images = re.findall(r'<img src="([^"]*po-(?:tutorial|practice)-v4-[^"]+)"', pages[po])
    require(len(images) == 3, 'expected three matching screenshots')
    for href in images:
        file = posixpath.normpath(posixpath.join(posixpath.dirname(po), href))
        require(file in files and file.endswith('-' + language + '.png'), 'image ' + href)
    lesson = pages[guide + 'first-invoice.md']
    sections = re.split(r'^## ', lesson, flags=re.MULTILINE)
    for period, wanted in [('0–3', []), ('3–6', ['1']), ('6–10', ['3']), ('10–15', [])]:
        matches = [part for part in sections if part.startswith(period + ' min')]
        require(len(matches) == 1, 'missing or duplicated invoice step ' + period)
        actual = re.findall(r'50-cases[.]md#chat-(\d+)', matches[0])
        require(actual == wanted, 'incorrect chat references at ' + period)
    examples = pages[guide + '50-cases.md']
    require(re.findall(r'^\| (\d+) \|', examples, re.M) == list(map(str, range(6, 51))), 'exercise IDs')
    require(examples.count('> ') >= 5 and examples.count('mcp-assistant-') == 6, 'chat coverage')
    for tag, count, filename in [('role', 5, 'README.md'), ('chat', 5, '50-cases.md'), ('set', 9, '50-cases.md')]:
        for i in range(1, count + 1):
            require(pages[guide + filename].count(f'id="{tag}-{i}"') == 1, f'{tag}-{i}')
    for href in re.findall('<img src="([^"]+)"', examples):
        require(href.endswith('-' + language + '.png'), 'chat language ' + href)
    require(f'workflow-validate/v1/{language}.vtt' in pages[guide + 'first-invoice.md'], 'captions')
    dates = set(re.findall(r'mcp-assistant-[a-z0-9]+-(\d{8})-', examples))
    for day in dates:
        recorded = date.fromisoformat(day)
        if date.today() - recorded > timedelta(days=90):
            print(f'::warning::{language} recheck screenshots from {recorded}')
    if tools:
        # Accept a tools/list snapshot without requiring a tenant token in CI.
        payload = json.loads(pathlib.Path(tools).read_text())
        items = payload.get('result', payload).get('tools', [])
        require(items, 'expected a non-empty MCP tools/list response')
        names = {item['name'] for item in items}
        pages = [read(root + 'advanced-functions-and-tools/docbits-mcp/' + f)
                 for f in ('README.md', 'examples.md')]
        listed = set(re.findall(r'`([a-z][a-z0-9]*_[a-z0-9_]+)`', '\n'.join(pages).replace('\\_', '_')))
        print(json.dumps({'snapshot_names': len(names), 'not_mentioned_on_two_pages': sorted(names - listed)}))
    print(f'{language} OK · 5 roles, 5 conversations, 45 exercises, 3 PO images')
    return hashlib.sha256(examples.encode()).hexdigest()


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('language')
    parser.add_argument('--ref')
    parser.add_argument('--tools', help='Optional local MCP tools/list JSON for a name comparison')
    args = parser.parse_args()
    check(args.language, args.ref, args.tools)
