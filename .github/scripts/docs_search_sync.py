#!/usr/bin/env python3
"""Sync docs.docbits.com markdown pages into the fulltextsearch docs index
(CORE-6111, Settings-Assistent doc search).

Four modes (diff/full ingest, plus purge and verify used by the manual
"Docs Search Rebuild" workflow and the post-sync self test):

  diff --before SHA --after SHA --lang LANG
      Push mode. Diffs the two commits under readme/, POSTs changed pages
      to /docs/ingest and deleted/renamed-away pages to /docs/delete.

  full --lang LANG [--reconcile-only]
      Walks every markdown page reachable from readme/SUMMARY.md at the
      current checkout. Without --reconcile-only: ingests every page (hash
      -skip keeps re-ingesting unchanged pages cheap — no re-embedding),
      then reconciles. Both the nightly cron AND workflow_dispatch run
      this full form: it's the safety net that catches whatever a
      diff-based push step missed — a squash-merge whose `before` SHA
      doesn't reflect what actually changed, a SUMMARY.md publication
      change, a replaced image asset, or a run that simply failed midway.
      --reconcile-only (delete-only, no re-ingest) is kept as a
      lighter-weight manual/ops option but nothing schedules it.

URL mapping (verified against 3+ live docs.docbits.com pages, see the PR
description): the site's root is `readme/` (see .gitbook.yaml `root: ./`),
each `.md` file's URL is its path relative to that root with the `.md`
suffix stripped, and `README.md` maps to its own directory (or `/` for the
top-level `readme/README.md`). A file not reachable from SUMMARY.md is NOT
published (docs.docbits.com 404s on it, confirmed on
`readme/setup/sso-configuration.md`, an orphan superseded by the nested
`administration-and-setup/.../sso-configuration/` page) — such files are
skipped rather than ingested as dead links.

DOCS_INGEST_URL / DOCS_INGEST_KEY come from the environment (the workflow
maps them from `secrets.DOCS_INGEST_URL` / `secrets.DOCS_INGEST_KEY`).
Credentials and the full URL are never logged; the preflight reports only
the hostname so an incorrectly configured target can be identified.
"""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import string
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# Folder the pages are read from, set by the workflows via DOCS_ROOT: the
# GitBook content root public_docs/ on main (English) and on every language
# branch. The all-languages sync runs from main and points DOCS_ROOT at a copy
# of that branch's public_docs/, so no language branch needs this script.
# The default only serves the unit tests.
README_ROOT = os.environ.get("DOCS_ROOT", "readme")
SUMMARY_PATH = os.path.join(README_ROOT, "SUMMARY.md")
BASE_DOCS_URL = "https://docs.docbits.com"
# GitBook's asset convention (see resolve_images_in_markdown) — an
# add/modify/delete/rename under here never touches a referencing page's
# OWN markdown, so the normal name-status diff never surfaces those
# pages on its own (see _pages_referencing_asset in run_diff).
_ASSET_DIR_PREFIX = README_ROOT + "/.gitbook/assets/"
_MD_LINK_RE = re.compile(r"\]\(([^)]+\.md)\)")

# Image hosts the chat is allowed to show. docs.docbits.com itself, and the
# GitBook per-space files CDN — a host named "<numeric-space-id>-files.
# gitbook.io" (confirmed live: main is 578966019-files.gitbook.io, de is
# 2396827744-files.gitbook.io — one GitBook "space" per language variant,
# each with its own numeric id; note the HYPHEN before "files", it is not
# a "<id>.files.gitbook.io" subdomain). Anything else (pasted
# googleusercontent.com links etc.) is dropped rather than shown in chat.
_ALLOWED_IMAGE_HOST_SUFFIXES = ("-files.gitbook.io",)
_ALLOWED_IMAGE_EXACT_HOSTS = ("docs.docbits.com",)

# GitBook's exported HTML image block: <figure><img src="..." alt="...">
# ...</figure>. Attribute order is not guaranteed, so the tag is matched
# first and its attributes parsed separately.
_IMG_TAG_RE = re.compile(r"<img\b([^>]*)>", re.IGNORECASE)
_IMG_ATTR_RE = re.compile(r'(\w+)\s*=\s*"([^"]*)"')
# Plain markdown ![alt](src) — also handled since not every image in this
# repo uses the GitBook HTML form.
_MD_IMAGE_RE = re.compile(
    r'!\[([^\]]*)\]\(\s*(?:<([^>\n]+)>|((?:\\.|[^()\s]|\((?:\\.|[^()])*\))+))'
    r'(?:\s+"[^"]*")?\s*\)'
)

# Extracts the real, directly-fetchable CDN url from GitBook's own
# docs.docbits.com/~gitbook/image?url=<encoded>&...&sign=<hmac>&... proxy —
# `sign` is a server-computed HMAC we cannot replicate, but the url it
# wraps needs no such signature (verified: 200 image/* with alt=media
# alone, see the PR description).
_GITBOOK_PROXY_IMG_SRC_RE = re.compile(r'src="(https://[^"]*~gitbook/image\?[^"]*)"')
_GITBOOK_PROXY_INNER_URL_RE = re.compile(r"[?&]url=([^&\"]+)")
_GIT_BLOB_SHA_RE = re.compile(r"git-blob-([0-9a-f]{40})")

# Per-run cache: {page_url: {blob_sha: resolved_absolute_url}}. One page
# has many images; fetch it once, not once per image.
_page_blob_url_cache: dict[str, dict[str, str]] = {}


def published_rel_path(md_path: str) -> str | None:
    """Map a repo-relative markdown path to its URL path segment.

    Returns None for paths outside readme/ (nothing else is published) or
    for filenames that don't end in .md. Returns "" for the top-level
    readme/README.md (the site root).
    """
    prefix = README_ROOT + "/"
    if not md_path.startswith(prefix):
        return None
    rel = md_path[len(prefix) :]
    if rel == "README.md":
        return ""
    if rel.endswith("/README.md"):
        return rel[: -len("/README.md")]
    if rel.endswith(".md"):
        return rel[: -len(".md")]
    return None


# Public URL segment of each GitBook language space. `docs.docbits.com/es/...`
# is a 404 and `/de/` only redirects, the real spaces are these folders
# (same names as the language_bridge folders). "" = site root (English).
LANG_URL_SLUG = {
    "main": "",
    "de": "deutsch",
    "es": "espanol",
    "fr": "french",
    "it": "italian",
    "nl": "dutch",
    "pl": "polish",
    "pt": "portuguese",
    "zh": "chinese",
}

# GitBook places the reference directly under the section. The similarly
# named course is a separate page. Both end in /ai-table, so matching
# the last segment alone cannot recover the public URL.
AI_TABLE_SOURCE = "end-user-and-partner-section/end-user-section/ai-table"
AI_TABLE_PUBLIC = "end-user-and-partner-section/ai-table"

# Legacy Chinese aliases for spaces that still use pinyin.
ZH_TOP_SEGMENT = {
    "overview-and-basics": "gai-shu-yu-ji-chu",
    "administration-and-setup": "guan-li-yu-she-zhi",
    "advanced-functions-and-tools": "gao-ji-gong-neng-yu-gong-ju",
    "end-user-and-partner-section": "zui-zhong-yong-hu-yu-he-zuo-huo-ban",
    "infor-integration-and-configuration": "infor-ji-cheng-yu-pei-zhi",
    "security": "security",
}


_SITEMAP_CACHE: dict[str, set[str] | None] = {}


def _live_urls(lang: str) -> set[str] | None:
    """Canonical page URLs of one language space, from GitBook's
    sitemap-pages.xml (cached). None when it cannot be fetched (the caller then
    keeps the path-derived URL)."""
    if lang in _SITEMAP_CACHE:
        return _SITEMAP_CACHE[lang]
    slug = LANG_URL_SLUG.get(lang, lang)
    url = f"{BASE_DOCS_URL}/{slug + '/' if slug else ''}sitemap-pages.xml"
    urls: set[str] | None
    try:
        request = urllib.request.Request(url, headers={"User-Agent": "docs-search-sync"})
        with urllib.request.urlopen(request, timeout=60) as response:
            xml = response.read().decode("utf-8", "replace")
        urls = {u.rstrip("/") for u in re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", xml)}
        if not urls:
            urls = None
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        print(f"::warning::sitemap {url} not available ({exc}); keeping path-derived URLs")
        urls = None
    _SITEMAP_CACHE[lang] = urls
    return urls


def _canonical(url: str, lang: str) -> str:
    """GitBook builds a page's URL from its position in SUMMARY.md, not from the
    file path (a page nested under another publishes below it), and a path-
    derived URL then 404s or only redirects. Pick the real URL from the
    sitemap: exact match, else the unique sitemap URL with the same last
    segment, else the one sharing the longest path suffix (needs >= 2 segments
    in common); otherwise keep the guess."""
    live = _live_urls(os.environ.get("SYNC_SITEMAP_LANG", lang))
    if not live or url in live:
        return url
    segments = url.split("/")
    candidates = [u for u in live if u.rsplit("/", 1)[-1] == segments[-1]]
    if len(candidates) == 1:
        return candidates[0]
    best, best_len, tie = None, 1, False
    for candidate in candidates:
        cs = candidate.split("/")
        n = 0
        while n < min(len(cs), len(segments)) and cs[-1 - n] == segments[-1 - n]:
            n += 1
        if n > best_len:
            best, best_len, tie = candidate, n, False
        elif n == best_len and best is not None:
            tie = True
    return best if best and not tie else url


def full_url(rel_path: str, lang: str) -> str:
    """Build the live docs.docbits.com URL for a page.

    The language spaces publish under their folder name (see LANG_URL_SLUG);
    English (`main`) at the site root. The path-derived guess is then replaced
    by the real URL from the space's sitemap (see _canonical)."""
    if rel_path == AI_TABLE_SOURCE or rel_path.startswith(AI_TABLE_SOURCE + "/"):
        rel_path = AI_TABLE_PUBLIC + rel_path[len(AI_TABLE_SOURCE):]
    elif lang == "zh" and rel_path:
        first, _, rest = rel_path.partition("/")
        rel_path = ZH_TOP_SEGMENT.get(first, first) + (f"/{rest}" if rest else "")
    slug = LANG_URL_SLUG.get(lang, lang)
    prefix = f"{BASE_DOCS_URL}/{slug}" if slug else BASE_DOCS_URL
    guess = prefix if not rel_path else f"{prefix}/{rel_path}"
    return _canonical(guess, lang) if rel_path else guess


def _parse_summary_links(text: str) -> set[str]:
    base_dir = os.path.dirname(SUMMARY_PATH)
    paths = set()
    for match in _MD_LINK_RE.finditer(text):
        target = match.group(1)
        if target.startswith("http://") or target.startswith("https://"):
            continue
        normalized = os.path.normpath(os.path.join(base_dir, target))
        paths.add(normalized.replace(os.sep, "/"))
    return paths


def published_paths_from_summary(text: str | None = None) -> set[str]:
    """Every markdown file SUMMARY.md actually links to, as repo-relative
    paths (e.g. {"readme/setup/README.md", "readme/setup/sso.md", ...}).

    A file that exists on disk but isn't reachable from SUMMARY.md is not
    a real docs.docbits.com page — ingesting it would put a dead link in
    search results.

    ``text`` lets a caller pass SUMMARY.md's content at a specific git ref
    (e.g. the push's `before` commit, via `_git_show`) instead of reading
    the current checkout from disk — used to detect newly-published pages
    across a SUMMARY.md change (see `_newly_published_paths` in run_diff).
    """
    if text is None:
        summary_file = os.path.join(REPO_ROOT, SUMMARY_PATH)
        if not os.path.exists(summary_file):
            return set()
        with open(summary_file, encoding="utf-8") as handle:
            text = handle.read()
    return _parse_summary_links(text)


def extract_title(markdown_text: str, fallback: str) -> str:
    for line in markdown_text.splitlines():
        stripped = line.strip()
        if stripped.startswith("# "):
            return stripped[2:].strip()
    return fallback


_NOINDEX_RE = re.compile(r"(?im)^\s*noindex\s*:\s*true\s*$")


def is_no_index(markdown_text: str) -> bool:
    """GitBook front matter can mark a page `noIndex: true` (draft/preview
    pages such as readme/overview-and-basics/diagram-preview/*, or an
    explicitly superseded `*_old.md` page). The site itself keeps such
    pages out of its own search/sitemap, so the docs search index does
    the same — only the YAML front matter block (between the leading
    `---` lines) is checked, so the word appearing in prose doesn't
    accidentally exclude a page.
    """
    if not markdown_text.startswith("---"):
        return False
    end = markdown_text.find("\n---", 3)
    if end == -1:
        return False
    front_matter = markdown_text[:end]
    return bool(_NOINDEX_RE.search(front_matter))


def _run_git(args: list[str]) -> str:
    result = subprocess.run(
        ["git", *args], cwd=REPO_ROOT, capture_output=True, text=True, check=True
    )
    return result.stdout


def _git_show(ref: str, path: str) -> str | None:
    """``git show {ref}:{path}``, or None if the file doesn't exist at that
    ref (e.g. SUMMARY.md was created in this very push)."""
    result = subprocess.run(
        ["git", "show", f"{ref}:{path}"],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        return None
    return result.stdout


def _is_allowed_image_host(url: str) -> bool:
    host = (urllib.parse.urlparse(url).hostname or "").lower()
    return host in _ALLOWED_IMAGE_EXACT_HOSTS or any(
        host.endswith(suffix) for suffix in _ALLOWED_IMAGE_HOST_SUFFIXES
    )


def _iter_raw_images(markdown_text: str) -> list[tuple[tuple[int, int], str, str]]:
    """Yield ((start, end), src, alt) for every image reference in document
    order — GitBook's exported `<figure><img src=... alt=...>` HTML form
    and plain markdown `![alt](src)` alike."""
    # Mask code rather than deleting it so match offsets still refer to the
    # original markdown. Release notes contain literal HTML image examples.
    lines: list[str] = []
    fence: tuple[str, int] | None = None
    list_indents: list[int] = []
    indented_code = False
    previous_blank = True
    for line in markdown_text.splitlines(keepends=True):
        expanded = line.expandtabs(4)
        indent = len(expanded) - len(expanded.lstrip(" "))
        blank = not line.strip()
        while list_indents and not blank and indent < list_indents[-1]:
            list_indents.pop()
        code_indent = (list_indents[-1] if list_indents else 0) + 4
        if not fence and not blank and indent >= code_indent and (indented_code or previous_blank):
            lines.append(" " * len(line))
            indented_code = True
            continue
        if not blank:
            indented_code = False
        item = re.match(r"^( *)(?:[-+*]|\d+[.)])(?: +|$)", expanded)
        if item and indent < code_indent:
            list_indents.append(item.end() or indent + 2)
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)", line)
        if fence:
            lines.append(" " * len(line))
            if (marker and marker[1][0] == fence[0]
                    and len(marker[1]) >= fence[1] and not marker[2].strip()):
                fence = None
        elif marker and not (marker[1][0] == "`" and "`" in marker[2]):
            fence = (marker[1][0], len(marker[1]))
            lines.append(" " * len(line))
        else:
            lines.append(line)
        previous_blank = blank
    searchable = "".join(lines)
    searchable = re.sub(
        r"(?<!`)(`+)(?!`)([\s\S]*?)(?<!`)\1(?!`)",
        lambda match: " " * len(match[0]), searchable,
    )
    found: list[tuple[tuple[int, int], str, str]] = []
    for match in _IMG_TAG_RE.finditer(searchable):
        attrs = dict(_IMG_ATTR_RE.findall(match.group(1)))
        src = attrs.get("src")
        if src:
            found.append((match.span(), src, attrs.get("alt", "")))
    for match in _MD_IMAGE_RE.finditer(searchable):
        found.append((match.span(), match.group(2) or match.group(3), match.group(1)))
    found.sort(key=lambda item: item[0][0])
    return found


def _fetch_page_blob_to_url_map(page_url: str) -> dict[str, str]:
    """Fetch the live rendered page and map every git-blob-sha embedded in
    its GitBook-proxied image urls to the underlying, directly-fetchable
    CDN url. Cached per page for the run.

    Returns {} (never raises) when the page can't be fetched — e.g. a
    brand-new page this same push introduced, which GitBook's own
    (separate, async) publish pipeline hasn't rendered yet. Callers treat
    an empty/missing lookup as "can't resolve this image right now" and
    drop it; the next full backfill (which re-fetches every page fresh)
    picks it up once the live site has caught up.
    """
    if page_url in _page_blob_url_cache:
        return _page_blob_url_cache[page_url]

    mapping: dict[str, str] = {}
    # A cold GitBook page can time out once while its cached rendering is
    # refreshed. Retry before caching an empty map and discarding every image
    # on that page. Persistent failures still produce a warning.
    delays = (2, 5)
    for attempt in range(len(delays) + 1):
        try:
            request = urllib.request.Request(
                page_url,
                headers={"User-Agent": "Mozilla/5.0 (compatible; DocBitsSync/1.0)"},
            )
            with urllib.request.urlopen(request, timeout=45) as response:
                page_html = response.read().decode("utf-8", "replace")
            break
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            transient = not isinstance(exc, urllib.error.HTTPError) or exc.code in (429, 500, 502, 503, 504)
            if isinstance(exc, urllib.error.HTTPError):
                exc.close()
            if transient and attempt < len(delays):
                print(f"retry page fetch {page_url}: {exc} (attempt {attempt + 2}/{len(delays) + 1})")
                time.sleep(delays[attempt])
                continue
            print(f"::warning::could not fetch {page_url} to resolve images: {exc}")
            _page_blob_url_cache[page_url] = mapping
            return mapping

    for match in _GITBOOK_PROXY_IMG_SRC_RE.finditer(page_html):
        proxied_src = html.unescape(match.group(1))
        inner_match = _GITBOOK_PROXY_INNER_URL_RE.search(proxied_src)
        if not inner_match:
            continue
        # External source images are already published through GitBook's
        # signed same-origin proxy. Preserve that exact URL; never invent a
        # signature or expand the Assistant's image-host allowlist.
        inner_url = urllib.parse.unquote(inner_match.group(1))
        proxy = urllib.parse.urlparse(proxied_src)
        if (proxy.scheme != "https" or proxy.hostname != "docs.docbits.com"
                or proxy.path != "/~gitbook/image"
                or not urllib.parse.parse_qs(proxy.query).get("sign")):
            continue
        resolved_url = inner_url if _is_allowed_image_host(inner_url) else proxied_src
        mapping[inner_url] = resolved_url
        blob_match = _GIT_BLOB_SHA_RE.search(inner_url)
        if blob_match and _is_allowed_image_host(inner_url):
            mapping[blob_match.group(1)] = inner_url

    _page_blob_url_cache[page_url] = mapping
    return mapping


def resolve_images_in_markdown(markdown_text: str, md_path: str, page_url: str) -> str:
    """Rewrite every image reference to a directly-fetchable absolute url on
    an allowed host, normalised to plain markdown `![alt](url)` (so
    fulltextsearch's chunker only needs one pattern regardless of the
    source form).

    - Already-absolute src on an allowed host (docs.docbits.com or a
      GitBook per-space files CDN): kept as-is.
    - Already-absolute src on another host: use its existing signed
      docs.docbits.com image proxy from the published page.
    - Relative src (GitBook's `.gitbook/assets/...` convention): resolved
      via the local file's git blob sha, matched against the live page's
      own rendered image urls (see `_fetch_page_blob_to_url_map`) — the
      one thing only the live site knows is which opaque filename segment
      GitBook assigned this particular upload. Dropped (with a warning,
      never a hard failure) when the local file is missing or the live
      page doesn't have a matching image yet.
    """
    images = _iter_raw_images(markdown_text)
    if not images:
        return markdown_text

    blob_map: dict[str, str] | None = None
    out: list[str] = []
    last_end = 0
    for (start, end), src, alt in images:
        out.append(markdown_text[last_end:start])
        last_end = end

        src = html.unescape(re.sub(r"\\([" + re.escape(string.punctuation) + r"])", r"\1", src))
        resolved: str | None = None
        if src.startswith("http://") or src.startswith("https://"):
            if _is_allowed_image_host(src):
                resolved = src
            else:
                if blob_map is None:
                    blob_map = _fetch_page_blob_to_url_map(page_url)
                resolved = blob_map.get(src)
        else:
            local_rel_path = os.path.normpath(
                os.path.join(os.path.dirname(md_path), urllib.parse.unquote(src))
            )
            local_abs_path = os.path.join(REPO_ROOT, local_rel_path)
            if os.path.exists(local_abs_path):
                blob_sha = _run_git(["hash-object", local_rel_path]).strip()
                if blob_map is None:
                    blob_map = _fetch_page_blob_to_url_map(page_url)
                resolved = blob_map.get(blob_sha)

        if resolved:
            out.append(f"![{alt}]({resolved})")
        else:
            print(f"::warning::dropping unresolvable image '{src}' in {md_path}")

    out.append(markdown_text[last_end:])
    return "".join(out)


def _call_endpoint(path: str, payload: dict, *, dry_run: bool) -> dict:
    if dry_run:
        print(f"[dry-run] POST {path}: {json.dumps(payload)[:200]}")
        return {}
    base_url = os.environ["DOCS_INGEST_URL"].rstrip("/")
    key = os.environ["DOCS_INGEST_KEY"]
    data = json.dumps(payload).encode("utf-8")
    # A long full sync meets gateway hiccups (502/503/504, timeouts) on the
    # shared ingress; one bad page must not fail a 40 minute run. Client
    # errors (4xx, e.g. 401/422) are never retried.
    delays = (5, 15, 45)
    for attempt in range(len(delays) + 1):
        request = urllib.request.Request(
            f"{base_url}{path}",
            data=data,
            headers={"Content-Type": "application/json", "X-Service-Key": key},
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=120) as response:
                return json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            body = exc.read().decode("utf-8", "replace")
            if exc.code in (502, 503, 504) and attempt < len(delays):
                print(f"::warning::POST {path} {exc.code}, retry {attempt + 1}/{len(delays)}")
                time.sleep(delays[attempt])
                continue
            print(f"::error::POST {path} failed ({exc.code}): {body}", file=sys.stderr)
            raise
        except (urllib.error.URLError, TimeoutError) as exc:
            if attempt < len(delays):
                print(f"::warning::POST {path} {exc}, retry {attempt + 1}/{len(delays)}")
                time.sleep(delays[attempt])
                continue
            print(f"::error::POST {path} failed: {exc}", file=sys.stderr)
            raise
    raise RuntimeError("unreachable")


_VIDEO_EMBED_RE = re.compile(
    r"\{%\s*embed\s+url=\"(https://docbits-videos\.fra1\.cdn\.digitaloceanspaces\.com/"
    r"settings-assistant/[A-Za-z0-9_.-]+/v\d+/[a-z]{2}\.mp4)\"\s*%\}"
)
_HEADING_RE = re.compile(r"^#{1,6}\s+(.*?)\s*#*\s*$")
MAX_VIDEOS_PER_PAGE = 20


def extract_videos(markdown_text: str, page_title: str) -> list[dict]:
    """Explainer videos of a page: every `{% embed url="...mp4" %}` on the
    docbits-videos CDN, in page order, titled by the nearest heading above it
    (a leading "3. " is dropped) or by the page title. The fulltext service
    stores them on every chunk of the page and the Assistant shows them as
    "Watch video" buttons; it validates the same URL pattern again."""
    videos: list[dict] = []
    seen: set[str] = set()
    heading = ""
    for line in markdown_text.splitlines():
        match = _HEADING_RE.match(line)
        if match:
            heading = re.sub(r"^\d+\.\s*", "", match.group(1)).strip()
            continue
        for embed in _VIDEO_EMBED_RE.finditer(line):
            url = embed.group(1)
            if url in seen:
                continue
            seen.add(url)
            videos.append({"title": (heading or page_title)[:200], "url": url})
    return videos[:MAX_VIDEOS_PER_PAGE]


def ingest_md_file(
    md_path: str,
    lang: str,
    commit_sha: str,
    *,
    dry_run: bool,
    published: set[str] | None = None,
) -> None:
    # Navigation changes are handled separately by run_diff; SUMMARY.md is
    # intentionally not a published page and must never generate a warning.
    if md_path == SUMMARY_PATH:
        return
    rel = published_rel_path(md_path)
    if rel is None:
        return
    if published is None:
        published = published_paths_from_summary()
    if md_path not in published:
        print(f"::warning::skip {md_path} — not reachable from SUMMARY.md")
        return
    with open(os.path.join(REPO_ROOT, md_path), encoding="utf-8") as handle:
        markdown_text = handle.read()
    if is_no_index(markdown_text):
        print(f"skip {md_path} — marked noIndex: true")
        return
    title = extract_title(markdown_text, fallback=rel.rsplit("/", 1)[-1] or "DocBits")
    url = full_url(rel, lang)
    markdown_text = resolve_images_in_markdown(markdown_text, md_path, url)
    videos = extract_videos(markdown_text, title)
    print(f"ingest {md_path} -> {url}" + (f" ({len(videos)} video)" if videos else ""))
    _call_endpoint(
        "/docs/ingest",
        {
            "url": url,
            "title": title,
            "lang": lang,
            "commit_sha": commit_sha,
            "markdown": markdown_text,
            "videos": videos,
        },
        dry_run=dry_run,
    )


def delete_md_file(md_path: str, lang: str, *, dry_run: bool) -> None:
    rel = published_rel_path(md_path)
    if rel is None:
        return
    url = full_url(rel, lang)
    print(f"delete {md_path} -> {url}")
    _call_endpoint("/docs/delete", {"url": url, "lang": lang}, dry_run=dry_run)


def _parse_name_status_z(raw: str) -> list[tuple[str, list[str]]]:
    """Parse ``git diff --name-status -z`` output into (status, paths)
    records.

    ``-z`` (NUL-separated, no path quoting) rather than the newline/tab
    default: git C-style-quotes any path containing a non-ASCII byte
    (umlauts, e.g. "Über") unless asked not to — the default parsing
    (`line.split("\t")` over `splitlines()`) silently fed those quoted,
    octal-escaped forms into every path-based check below, which would
    then never match a real file on disk.
    """
    tokens = raw.split("\0")
    if tokens and tokens[-1] == "":
        tokens.pop()
    records: list[tuple[str, list[str]]] = []
    i = 0
    while i < len(tokens):
        status = tokens[i]
        i += 1
        if status.startswith("R"):
            old_path, new_path = tokens[i], tokens[i + 1]
            i += 2
            records.append((status, [old_path, new_path]))
        else:
            path = tokens[i]
            i += 1
            records.append((status, [path]))
    return records


def run_diff(before: str, after: str, lang: str, *, dry_run: bool) -> None:
    # Both SHAs must already be present locally — the workflow's checkout
    # step uses fetch-depth: 0 so this is a plain local diff, no network
    # call. (Fetching by bare SHA from origin is not reliably supported
    # across git hosting providers, so we deliberately don't attempt it
    # here — a missing SHA should fail loudly instead.)
    output = _run_git(
        [
            "diff",
            "--name-status",
            "--find-renames",
            "-z",
            before,
            after,
            "--",
            README_ROOT,
        ]
    )
    records = _parse_name_status_z(output)

    processed_paths: set[str] = set()
    summary_touched = False
    changed_assets: set[str] = set()

    # Pass 1: compute every URL this run will (re-)ingest, before any
    # delete runs. A same-URL replacement isn't always a git rename ("R")
    # — content different enough to fall below --find-renames' similarity
    # threshold makes git emit independent "A"/"D" records instead (e.g.
    # readme/foo/README.md -> readme/foo.md with a full rewrite, both
    # publishing at "/foo"). Whichever shape git reports, a delete must
    # never remove the url this same run just (re-)ingested.
    ingest_urls: set[str] = set()
    for status, paths in records:
        if status.startswith("R"):
            candidate_path = paths[1]
        elif status in ("A", "M"):
            candidate_path = paths[0]
        else:
            continue
        rel = published_rel_path(candidate_path)
        if rel is not None:
            ingest_urls.add(full_url(rel, lang))

    def _skip_delete_if_reingested(md_path: str) -> bool:
        rel = published_rel_path(md_path)
        url = full_url(rel, lang) if rel is not None else None
        if url is not None and url in ingest_urls:
            print(
                f"skip delete for {md_path} — its published url is also "
                "(re-)ingested in this run"
            )
            return True
        return False

    for status, paths in records:
        if SUMMARY_PATH in paths:
            summary_touched = True
        for path in paths:
            if path.startswith(_ASSET_DIR_PREFIX):
                changed_assets.add(path)
        if status.startswith("R"):
            old_path, new_path = paths
            # Ingest the new location BEFORE deleting the old one — a
            # renamed page must never have a moment with zero search
            # presence (Codex review: the reverse order briefly makes an
            # unchanged page invisible to search_docs).
            ingest_md_file(new_path, lang, after, dry_run=dry_run)
            if not _skip_delete_if_reingested(old_path):
                delete_md_file(old_path, lang, dry_run=dry_run)
            processed_paths.update(paths)
        elif status == "D":
            if not _skip_delete_if_reingested(paths[0]):
                delete_md_file(paths[0], lang, dry_run=dry_run)
            processed_paths.add(paths[0])
        elif status in ("A", "M"):
            ingest_md_file(paths[0], lang, after, dry_run=dry_run)
            processed_paths.add(paths[0])
        else:
            print(f"::warning::unhandled git status '{status}' for {paths}")

    if summary_touched:
        _ingest_newly_published_pages(
            before, after, lang, processed_paths, dry_run=dry_run
        )

    if changed_assets:
        _reingest_pages_referencing_changed_assets(
            changed_assets, lang, after, processed_paths, dry_run=dry_run
        )


def _pages_referencing_asset(asset_repo_path: str) -> set[str]:
    """Every markdown file under readme/ whose raw text references
    ``asset_repo_path`` (e.g. "readme/.gitbook/assets/foo.png") by path.

    Matched on the path relative to README_ROOT (".gitbook/assets/
    foo.png") rather than the full repo-relative path: a page's actual
    reference is a relative link whose "../" prefix depth depends on how
    deep that page sits (see resolve_images_in_markdown), but the part
    after README_ROOT is always the same regardless of depth.
    """
    if not asset_repo_path.startswith(README_ROOT + "/"):
        return set()
    asset_rel_to_readme = asset_repo_path[len(README_ROOT) + 1 :]

    referencing: set[str] = set()
    readme_dir = os.path.join(REPO_ROOT, README_ROOT)
    for root, _dirs, files in os.walk(readme_dir):
        for name in files:
            if not name.endswith(".md"):
                continue
            md_abs_path = os.path.join(root, name)
            md_repo_path = os.path.relpath(md_abs_path, REPO_ROOT).replace(
                os.sep, "/"
            )
            try:
                with open(md_abs_path, encoding="utf-8") as handle:
                    text = handle.read()
            except OSError:
                continue
            if asset_rel_to_readme in text:
                referencing.add(md_repo_path)
    return referencing


def _reingest_pages_referencing_changed_assets(
    changed_assets: set[str],
    lang: str,
    after: str,
    already_processed: set[str],
    *,
    dry_run: bool,
) -> None:
    """An asset (image under .gitbook/assets/) was added, modified,
    deleted or renamed in this push. The markdown page(s) that embed it
    reference it by PATH, not by content — none of those pages' own
    files are necessarily touched in the diff, so the normal name-status
    loop never surfaces them on its own. Re-ingesting picks up the new
    resolved image URL (or correctly drops it if the asset was removed).
    """
    published = published_paths_from_summary()
    to_reingest: set[str] = set()
    for asset_path in sorted(changed_assets):
        referencing = _pages_referencing_asset(asset_path)
        newly_found = referencing - already_processed
        if newly_found:
            print(
                f"asset changed: {asset_path} -> re-ingesting "
                f"{sorted(newly_found)}"
            )
        to_reingest |= newly_found

    for md_path in sorted(to_reingest):
        ingest_md_file(md_path, lang, after, dry_run=dry_run, published=published)


def _ingest_newly_published_pages(
    before: str, after: str, lang: str, already_processed: set[str], *, dry_run: bool
) -> None:
    """SUMMARY.md changed in this push — a page can become newly published
    (added to the nav) without its own file being touched in the diff at
    all (e.g. an existing, previously-orphaned page just gets linked in).
    Ingest every such page immediately rather than waiting for the
    nightly full sync to notice."""
    before_published = published_paths_from_summary(
        text=_git_show(before, SUMMARY_PATH) or ""
    )
    after_published = published_paths_from_summary()  # current checkout = after

    newly_published = (after_published - before_published) - already_processed
    for md_path in sorted(newly_published):
        print(f"newly published via SUMMARY.md change: {md_path}")
        ingest_md_file(
            md_path, lang, after, dry_run=dry_run, published=after_published
        )


def run_guides(lang: str, *, dry_run: bool) -> None:
    """Refresh a fixed set of public pages. Never reconcile a partial tree."""
    published = published_paths_from_summary()
    live = _live_urls(lang)
    files = ("practice/README.md", "practice/first-invoice.md", "practice/50-cases.md",
             AI_TABLE_SOURCE + "/README.md")
    paths = [os.path.join(README_ROOT, path) for path in files]
    for path in paths:
        rel = published_rel_path(path)
        if path not in published or not rel or not live or full_url(rel, lang) not in live:
            raise SystemExit(f"Cannot confirm publication of {path} in {lang}")
    ref = "HEAD" if lang == "main" else "origin/" + lang
    commit_sha = _run_git(["rev-parse", ref]).strip()
    for path in paths:
        ingest_md_file(path, lang, commit_sha, dry_run=dry_run, published=published)


def run_full(lang: str, *, reconcile_only: bool, dry_run: bool) -> None:
    commit_sha = _run_git(["rev-parse", "HEAD"]).strip()
    published_set = published_paths_from_summary()
    published = sorted(published_set)

    if not reconcile_only:
        for md_path in published:
            ingest_md_file(
                md_path, lang, commit_sha, dry_run=dry_run, published=published_set
            )

    urls = []
    for md_path in published:
        rel = published_rel_path(md_path)
        if rel is None:
            continue
        try:
            with open(os.path.join(REPO_ROOT, md_path), encoding="utf-8") as handle:
                markdown_text = handle.read()
        except OSError:
            continue
        if is_no_index(markdown_text):
            continue
        urls.append(full_url(rel, lang))
    print(f"reconcile lang={lang}: keeping {len(urls)} urls")
    _call_endpoint("/docs/reconcile", {"lang": lang, "urls": urls}, dry_run=dry_run)


# One real question per language and the page that must answer it. `verify`
# asks the live search (hybrid kNN + BM25 + rerank through DigitalOcean
# serverless) and fails the run when the page is missing from the top hits or
# when the service had to fall back to BM25 only (= embedding/rerank broken).
VERIFY_PAGE = AI_TABLE_SOURCE
VERIFY_QUERIES = {
    "main": "How do I read the AI table and what does each button do?",
    "de": "Wie lese ich die KI-Tabelle und was macht jede Schaltfläche?",
    "es": "¿Cómo leo la tabla AI y qué hace cada botón?",
    "fr": "Comment lire le tableau IA et que fait chaque bouton ?",
    "it": "Come leggo la tabella AI e cosa fa ogni pulsante?",
    "nl": "Hoe lees ik de AI-tabel en wat doet elke knop?",
    "pl": "Jak czytać tabelę AI i co robi każdy przycisk?",
    "pt": "Como leio a tabela AI e o que faz cada botão?",
    "zh": "如何阅读 AI 表格，每个按钮有什么作用？",
}


def purge_lang(lang: str, *, dry_run: bool) -> None:
    """Drop one language's whole index (manual rebuild); the next ingest
    re-creates it. Other languages are untouched."""
    result = _call_endpoint("/docs/purge", {"lang": lang}, dry_run=dry_run)
    print(f"purge lang={lang}: index_deleted={result.get('index_deleted')}")


def verify_lang(lang: str, *, dry_run: bool) -> None:
    query = VERIFY_QUERIES[lang]
    result = _call_endpoint(
        "/docs/search", {"query": query, "lang": lang, "k": 5}, dry_run=dry_run
    )
    if dry_run:
        return
    hits = result.get("hits", [])
    urls = [hit.get("url", "") for hit in hits]
    print(f"verify lang={lang}: {len(hits)} hits for {query!r}")
    for hit in hits:
        print(f"  {hit.get('score', 0):.3f} {hit.get('url')}")
    problems = []
    if not hits:
        problems.append("no hits (index empty or language not indexed)")
    if result.get("fallback_bm25_only"):
        problems.append(
            "fallback_bm25_only=true: DigitalOcean embedding/rerank was not used"
        )
    expected_prefix = full_url(VERIFY_PAGE, lang)
    if hits and not any(url == expected_prefix or url.startswith(expected_prefix + "/") for url in urls):
        problems.append(f"expected page {expected_prefix} not in the top 5")
    space = full_url("", lang)
    language_slugs = {slug for slug in LANG_URL_SLUG.values() if slug}
    wrong_lang = [
        u for u in urls
        if not (u == space or u.startswith(space + "/"))
        or (lang == "main" and urllib.parse.urlparse(u).path.strip("/").split("/")[0] in language_slugs)
    ]
    if wrong_lang:
        problems.append(f"hits outside the {lang} language space: {wrong_lang[:2]}")
    if problems:
        for problem in problems:
            print(f"::error::verify lang={lang}: {problem}", file=sys.stderr)
        sys.exit(1)
    print(f"verify lang={lang}: OK")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["diff", "guides", "full", "purge", "verify", "preflight"])
    parser.add_argument("--lang", required=True)
    parser.add_argument("--before")
    parser.add_argument("--after")
    parser.add_argument("--reconcile-only", action="store_true")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print planned calls instead of hitting DOCS_INGEST_URL.",
    )
    args = parser.parse_args()

    if not args.dry_run and (
        "DOCS_INGEST_URL" not in os.environ or "DOCS_INGEST_KEY" not in os.environ
    ):
        print(
            "::error::DOCS_INGEST_URL / DOCS_INGEST_KEY are not set — "
            "see the repo secrets setup in the CORE-6111 PR description.",
            file=sys.stderr,
        )
        sys.exit(1)

    if args.lang not in VERIFY_QUERIES and not (args.mode == "preflight" and args.lang == "all"):
        parser.error("unsupported documentation language")

    # Probe through the SAME authenticated docs route as ingest. An
    # unauthenticated OpenAPI request can be routed to another release lane.
    # This is read-only and accepts empty indices: it checks language support,
    # while `verify` checks relevance and hybrid search after synchronization.
    if args.mode != "verify" and not args.dry_run:
        host = urllib.parse.urlsplit(os.environ["DOCS_INGEST_URL"]).hostname
        print(f"service preflight: host={host}", flush=True)
        languages = VERIFY_QUERIES if args.lang == "all" else [args.lang]
        for lang in languages:
            _call_endpoint(
                "/docs/search",
                {"query": "documentation language compatibility check", "lang": lang, "k": 1},
                dry_run=False,
            )
            print(f"service preflight: lang={lang} OK", flush=True)
    if args.mode == "preflight":
        return

    if args.mode == "guides":
        run_guides(args.lang, dry_run=args.dry_run)
        return
    if args.mode == "purge":
        purge_lang(args.lang, dry_run=args.dry_run)
        return
    if args.mode == "verify":
        verify_lang(args.lang, dry_run=args.dry_run)
        return
    if args.mode == "diff":
        if not args.before or not args.after:
            parser.error("diff mode requires --before and --after")
        # A force-push or the very first push on a branch can hand us a
        # null `before` SHA (GitHub's documented all-zeros sentinel) —
        # there is nothing to diff against, so fall back to a full sync.
        if set(args.before) == {"0"}:
            run_full(args.lang, reconcile_only=False, dry_run=args.dry_run)
        else:
            run_diff(args.before, args.after, args.lang, dry_run=args.dry_run)
    else:
        run_full(args.lang, reconcile_only=args.reconcile_only, dry_run=args.dry_run)


if __name__ == "__main__":
    main()
