import unittest

from audit_docs import compare, inspect, links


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
                              ["missing-target", "missing-page", "duplicate-navigation", "check-language", "heading-only"])

    def test_older_media_and_translation(self):
        data = {"de": {"topics": [], "issues": [], "videos": [["movie", 1, "de", "page"]]},
                "en": {"topics": ["page"], "issues": [], "videos": [["movie", 2, "en", "page"]]}}
        self.assertCountEqual([x[1] for x in compare(data)], ["review-video-version", "check-translation"])
