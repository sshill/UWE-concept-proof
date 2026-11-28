#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# [AI_PROVENANCE: TIER_1 | MODEL: qwen2.5-coder:1.5b]
import sys
sys.dont_write_bytecode = True

import contextlib
import copy
import io
import re
import sys
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path
from unittest import mock
from urllib.parse import unquote, urlsplit

sys.dont_write_bytecode = True

import build_uwe_site as site


class PageLinks(HTMLParser):
    def __init__(self, content):
        super().__init__()
        self.links = []
        self.ids = set()
        self.segments = []
        self.feed(content)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag == "a" and attrs.get("name"):
            self.ids.add(attrs["name"])
        for key in ("href", "src"):
            if attrs.get(key):
                self.links.append(attrs[key])
        if "spec-seg" in attrs.get("class", "").split():
            self.segments.append(attrs)


class TestSiteBuild(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temporary = tempfile.TemporaryDirectory(prefix="uwe-site-test-")
        cls.addClassCleanup(temporary.cleanup)
        cls.docs = Path(temporary.name) / "docs"
        with mock.patch.object(site, "DOCS", cls.docs), contextlib.redirect_stdout(io.StringIO()):
            site.main()
        cls.pages = {
            path: PageLinks(path.read_text(encoding="utf-8"))
            for path in cls.docs.rglob("*.html")
        }

    def test_build_exposes_new_cases_and_c4_articles(self):
        for case in site.CASES_DATA:
            with self.subTest(case=case["id"]):
                self.assertTrue((self.docs / "cases" / f"{case['slug']}.html").is_file())
        c4_index = self.pages[self.docs / "c4" / "index.html"]
        self.assertIn("officer.html", c4_index.links)
        self.assertIn(Path(site.C4_JOINT_OP_PATH).name, c4_index.links)
        article = self.pages[self.docs / site.C4_JOINT_OP_PATH]
        self.assertIn("../cases/32-izzy-fried-c4.html", article.links)
        self.assertIn("https://lnkd.in/p/d9qXKrmm", article.links)
        sitemap = (self.docs / "sitemap.xml").read_text(encoding="utf-8")
        self.assertIn(f"{site.BASE_URL}/{site.C4_JOINT_OP_PATH}", sitemap)

    def test_c4_is_not_rendered_as_a_physical_taxonomy(self):
        index = self.pages[self.docs / "domains" / "index.html"]
        self.assertNotIn("c4.html", index.links)
        self.assertIn("../c4/index.html", index.links)
        self.assertFalse((self.docs / "domains" / "c4.html").exists())
        for domain in site.DOMAINS_DATA:
            for slug in domain["cases"]:
                self.assertIn(f"../cases/{slug}.html", index.links)
        case = self.pages[self.docs / "cases" / "32-izzy-fried-c4.html"]
        self.assertIn("../c4/index.html", case.links)
        self.assertIn(f"../{site.C4_JOINT_OP_PATH}", case.links)

    def test_category_filters_and_spectrum_keep_c4_without_losing_percentages(self):
        pills, _ = site.render_filter_pills()
        self.assertIn('data-domain-filter="C4"', pills)
        spectrum = PageLinks(site.render_spectrum_bar())
        categories = {segment["data-domain-filter"] for segment in spectrum.segments}
        self.assertEqual(categories, {case["domain"] for case in site.CASES_DATA})
        widths = [
            int(re.search(r"width:(\d+)%", segment["style"]).group(1))
            for segment in spectrum.segments
        ]
        self.assertEqual(sum(widths), 100)

    def test_all_generated_local_files_and_anchors_resolve(self):
        for path, page in self.pages.items():
            for link in page.links:
                parts = urlsplit(link)
                if parts.scheme or parts.netloc:
                    continue
                with self.subTest(page=str(path.relative_to(self.docs)), link=link):
                    target = (path.parent / unquote(parts.path)).resolve() if parts.path else path
                    if target.is_dir():
                        target /= "index.html"
                    self.assertTrue(target.is_file(), f"Missing target: {target}")
                    if parts.fragment and target in self.pages:
                        self.assertIn(unquote(parts.fragment), self.pages[target].ids)

    def test_validator_still_rejects_an_undeclared_collision(self):
        cases = copy.deepcopy(site.CASES_DATA)
        cases[0]["token"] = cases[2]["token"]
        with self.assertRaisesRegex(ValueError, "Unauthorized token collision"):
            site.validate_uwe_integrity(cases, site.VENDORS_DATA, site.DOMAINS_DATA, self.docs)

    def test_validator_rejects_wrong_domain_token_format(self):
        for domain, token in (("UAV", "UAV: 24-MO-SB"), ("C4", "C4: MB-HR-GW")):
            with self.subTest(domain=domain):
                cases = copy.deepcopy(site.CASES_DATA)
                case = next(case for case in cases if case["domain"] == domain)
                case["token"] = token
                with self.assertRaisesRegex(ValueError, "malformed token"):
                    site.validate_uwe_integrity(cases, site.VENDORS_DATA, site.DOMAINS_DATA, self.docs)

    def test_validator_rejects_wrong_physical_domain_assignment(self):
        domains = copy.deepcopy(site.DOMAINS_DATA)
        domains[0]["cases"][0], domains[2]["cases"][0] = (
            domains[2]["cases"][0], domains[0]["cases"][0]
        )
        with self.assertRaisesRegex(ValueError, "Incorrect case assignment"):
            site.validate_uwe_integrity(site.CASES_DATA, site.VENDORS_DATA, domains, self.docs)

    def test_consulting_page_and_navigation(self):
        self.assertTrue((self.docs / "consulting.html").is_file())
        consulting_page = self.pages[self.docs / "consulting.html"]
        self.assertIn("index.html#benchmarks", consulting_page.links)
        self.assertIn(self.docs / "index.html", self.pages)
        self.assertIn("benchmarks", self.pages[self.docs / "index.html"].ids)
        index_page = self.pages[self.docs / "index.html"]
        self.assertIn("consulting.html", index_page.links)
        sitemap = (self.docs / "sitemap.xml").read_text(encoding="utf-8")
        self.assertIn(f"{site.BASE_URL}/consulting.html", sitemap)


def test_consulting_extra(self):
    index_page = self.pages[self.docs / "index.html"]
    self.assertIn("consulting.html#contact", index_page.links)
    for case in site.CASES_DATA:
        slug = case["slug"]
        case_page = self.pages[self.docs / "cases" / f"{slug}.html"]
        self.assertIn("../consulting.html#contact", case_page.links)
    consulting_html = (self.docs / "consulting.html").read_text(encoding="utf-8")
    self.assertIn("hillmtz@gmail.com", consulting_html)
    self.assertIn("contact-email", consulting_html)
    self.assertIn("UWE Systems Architecture &amp; Advisory", consulting_html)
    self.assertNotIn("wartime", consulting_html.lower())
    self.assertNotIn("interdiction shield", consulting_html.lower())
    sitemap = (self.docs / "sitemap.xml").read_text(encoding="utf-8")
    self.assertIn("<priority>0.9</priority>", sitemap)

TestSiteBuild.test_consulting_extra = test_consulting_extra


if __name__ == "__main__":
    unittest.main()
