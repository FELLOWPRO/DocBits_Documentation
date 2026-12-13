"""Audit one sparse GitBook checkout per language. No tenant or CDN access."""
import argparse
import collections
import json
import posixpath
import re
import subprocess
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

from markdown_it import MarkdownIt

MD = MarkdownIt("commonmark").enable("table")
LOCALES = "en de es fr it nl pl pt zh".split()
MEDIA = re.compile(r"(?:^|[-_/.])(en|de|es|fr|it|nl|pl|pt|zh)(?:-\d{4,8})?\.(?:png|webp|jpe?g|mp4|vtt)$", re.I)
VERSION = re.compile(r"^(https://docbits-videos\.fra1\.cdn\.digitaloceanspaces\.com/.*)/v(\d+)/([^/]+)\.mp4$")


SHARED = ("https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/"
          "refs/heads/main/public_docs/")


class Tags(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = []

    def handle_starttag(self, name, attrs):
        key = {"a": "href", "img": "src", "video": "src", "source": "src"}.get(name)
        if key and dict(attrs).get(key):
            self.urls.append(dict(attrs)[key])


def links(text):
    """Include GitBook blocks and HTML inside tables, exclude source examples."""
    tags = Tags()
    for block in MD.parse(text):
        for token in block.children or [block]:
            if token.type in ("link_open", "image"):
                yield token.attrGet("href" if token.type == "link_open" else "src")
            elif token.type in ("html_inline", "html_block"):
                tags.feed(token.content)
            elif token.type == "text":
                yield from re.findall(r'{%\s*(?:file|embed|content-ref)\s+(?:src|url)="([^"]+)"', token.content)
    yield from tags.urls


def canonical(path):
    return re.sub(r"(?:/README)?\.md$", "", path)


def inspect(lang, pages, files, shared=None):
    problems, versions = [], []
    def report(kind, page, target=""):
        problems.append([lang, kind, page, target])

    nav = [unquote(x) for x in links(pages["SUMMARY.md"]) if x and x.endswith(".md") and not urlsplit(x).scheme]
    published = set(nav)
    for path, count in collections.Counter(nav).items():
        if count > 1:
            report("duplicate-navigation", path)
        if path not in pages:
            report("missing-page", path)
            continue
        body = pages[path]
        if not re.sub(r"(?ms)\A---\s*\n.*?\n---\s*\n", "", body).strip().partition("\n")[2].strip():
            report("heading-only", path)
        has_next = False
        for href in set(links(body)):
            url = urlsplit(href)
            if not url.path:
                continue
            media = MEDIA.search(url.path)
            if media and media[1].lower() != lang:
                report("check-language", path, posixpath.basename(url.path))
            match = VERSION.fullmatch(href)
            if match:
                versions.append((match[1], int(match[2]), lang, path))
            if shared is not None and href.startswith(SHARED):
                asset = unquote(urlsplit(href[len(SHARED):]).path)
                shared.append([lang, path, asset])
            if url.scheme or url.netloc:
                continue
            dest = posixpath.normpath(posixpath.join(posixpath.dirname(path), unquote(url.path))) if not url.path.startswith("/") else unquote(url.path[1:])
            # GitBook directory links such as ./#step refer to the index.
            # A legacy sibling foo.md can coexist with the published foo/README.md.
            candidates = (dest, dest + "/README.md", dest + ".md")
            if url.path.endswith("/"):
                candidates = (dest + "/README.md", dest + ".md")
            target = next((name for name in candidates if name in files), None)
            if target is None:
                report("missing-target", path, dest)
            elif target.endswith(".md") and target not in published:
                report("unpublished-target", path, target)
            elif target in published and target in pages and target != path:
                has_next = True
        if not has_next:
            report("no-related-page", path)
    return {canonical(x) for x in nav}, problems, versions


def snapshot(folder, lang):
    files = subprocess.check_output(["git", "ls-files", "-z", "--", "public_docs"], cwd=folder).decode().split("\0")
    files = {f.removeprefix("public_docs/") for f in files if f}
    root = Path(folder) / "public_docs"
    pages = {f: (root / f).read_text() for f in files if f.endswith(".md") and not f.startswith(".gitbook/") and (root / f).is_file()}
    shared = []
    topics, issues, videos = inspect(lang, pages, files, shared)
    if not topics:
        raise ValueError(f"{lang}: no navigation entries")
    return {"topics": sorted(topics), "issues": issues, "videos": videos,
            "shared": shared,
            "assets": sorted(f for f in files if f.startswith(".gitbook/assets/")) if lang == "en" else []}


def compare(data):
    issues = [i for d in data.values() for i in d["issues"]]
    assets = set(data["en"].get("assets", []))
    for lang, d in data.items():
        for _, page, asset in d.get("shared", []):
            if asset not in assets:
                issues.append([lang, "missing-shared-asset", page, asset])
        for topic in set(data["en"]["topics"]) - set(d["topics"]):
            issues.append([lang, "check-translation", topic, ""])
    videos = [v for d in data.values() for v in d["videos"]]
    latest = collections.defaultdict(int)
    for name, version, lang, page in videos:
        latest[name] = max(version, latest[name])
    for name, version, lang, page in videos:
        if version < latest[name]:
            issues.append([lang, "review-video-version", page, f"{name}/v{version} vs v{latest[name]}"])
    return sorted(issues)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--language", choices=LOCALES)
    parser.add_argument("--root", default=".")
    opts = parser.parse_args()
    opts.out.mkdir(exist_ok=True, parents=True)
    if opts.language:
        data = snapshot(opts.root, opts.language)
        (opts.out / f"{opts.language}.json").write_text(json.dumps(data, ensure_ascii=False))
        print(opts.language, len(data["topics"]), "navigation topics")
    else:
        issues = compare({l: json.loads((opts.out / f"{l}.json").read_text()) for l in LOCALES})
        (opts.out / "report.json").write_text(json.dumps(issues, ensure_ascii=False, indent=2))
        for kind, count in sorted(collections.Counter(i[1] for i in issues).items()):
            print(f"::warning::{kind}: {count} — see report.json")
        # Filenames and cross-language version differences are review hints.
        blocking = {"missing-page", "duplicate-navigation", "missing-target",
                    "unpublished-target", "heading-only", "no-related-page", "missing-shared-asset"}
        failures = [row for row in issues if row[1] in blocking]
        for language, kind, page, target in failures[:30]:
            print(f"::error::{language} {kind} {page} {target}")
        if failures:
            raise SystemExit(f"{len(failures)} navigation or content errors. See report.json")
