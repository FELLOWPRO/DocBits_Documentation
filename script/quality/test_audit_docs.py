import unittest

from audit_docs import SHARED, compare, inspect, links


class DocsQuality(unittest.TestCase):
    def test_examples_are_not_assets(self):
        body = """```html
<img src="example.png">
```
| File | Image |
| --- | --- |
| [file](<a b.pdf>) | <img src="pic-de.png"> |

{% file src="real.pdf" %}

![image](picture.png)
"""
        self.assertCountEqual(links(body), ["a%20b.pdf", "pic-de.png", "real.pdf", "picture.png"])

    def test_navigation_and_locales(self):
        pages = {"SUMMARY.md": "* [A](a.md)\n* [A](a.md)\n* [Missing](b.md)\n* [C](c.md)",
                 "a.md": "# Heading\n",
                 "c.md": "# C\n\n![image](pic-fr.png) [PDF](<a b.pdf>)"}
        _, issues, _ = inspect("de", pages, {*pages, "a b.pdf"})
        self.assertCountEqual([row[1] for row in issues],
                              ["missing-target", "missing-page", "duplicate-navigation", "check-language", "heading-only",
                               "no-related-page", "no-related-page"])

    def test_older_media_and_translation(self):
        data = {"de": {"topics": [], "issues": [], "videos": [["movie", 1, "de", "page"]]},
                "en": {"topics": ["page"], "issues": [], "videos": [["movie", 2, "en", "page"]]}}
        self.assertCountEqual([x[1] for x in compare(data)], ["review-video-version", "check-translation"])

    def test_self_links_and_unpublished_files_are_not_next_steps(self):
        pages = {"SUMMARY.md": "* [A](a.md)",
                 "a.md": "# A\n\n[Self](a.md#section) [Private](draft.md) [External](https://example.org)",
                 "draft.md": "# Work in progress"}
        _, issues, _ = inspect("en", pages, set(pages))
        self.assertCountEqual([row[1] for row in issues], ["unpublished-target", "no-related-page"])

    def test_related_pages_in_nested_folders_and_gitbook_blocks(self):
        pages = {"SUMMARY.md": "* [A](a.md)\n* [B](sub/README.md)",
                 "a.md": "# A\n\n[Details](sub/#details)",
                 "sub/README.md": '# B\n\n{% content-ref url="../a.md" %}'}
        _, issues, _ = inspect("en", pages, set(pages))
        self.assertEqual(issues, [])

    def test_external_main_assets_checked_against_main_only(self):
        shared = []
        pages = {"SUMMARY.md": "* [A](a.md)",
                 "a.md": f"# A\n\n![A]({SHARED}.gitbook/assets/old%20image.png?raw=1)"}
        inspect("de", pages, {*pages, ".gitbook/assets/old image.png"}, shared)
        base = {"topics": [], "videos": [], "issues": []}
        data = {"de": dict(base, shared=shared), "en": dict(base, assets=[])}
        self.assertEqual(compare(data), [["de", "missing-shared-asset", "a.md",
                                          ".gitbook/assets/old image.png"]])
        data["en"]["assets"].append(".gitbook/assets/old image.png")
        self.assertEqual(compare(data), [])

    def test_published_directory_wins_over_stale_sibling(self):
        pages = {"SUMMARY.md": "* [A](foo/README.md)\n* [B](foo/b.md)",
                 "foo/README.md": "# Overview\n\n[Step](./#step) [B](b.md)",
                 "foo/b.md": "# B\n\n[Overview](./)",
                 "foo.md": "# Old copy"}
        _, issues, _ = inspect("en", pages, set(pages))
        self.assertEqual(issues, [])
        pages["foo/b.md"] = "# B\n\n[Old](../foo.md)"
        _, issues, _ = inspect("en", pages, set(pages))
        self.assertCountEqual([row[1] for row in issues], ["unpublished-target", "no-related-page"])
