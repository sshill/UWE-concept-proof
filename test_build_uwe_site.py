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
import xml.etree.ElementTree as ET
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
        self.canonical = []
        self.nav_links = []
        self._in_main_nav = False
        self.feed(content)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "link" and "canonical" in attrs.get("rel", "").split():
            self.canonical.append(attrs.get("href"))
        if tag == "nav":
            self._in_main_nav = "nav-links" in attrs.get("class", "").split()
        if tag == "a" and self._in_main_nav:
            self.nav_links.append(attrs)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag == "a" and attrs.get("name"):
            self.ids.add(attrs["name"])
        for key in ("href", "src"):
            if attrs.get(key):
                self.links.append(attrs[key])
        if "spec-seg" in attrs.get("class", "").split():
            self.segments.append(attrs)

    def handle_endtag(self, tag):
        if tag == "nav":
            self._in_main_nav = False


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

    def test_hub_lists_six_postulates_without_claiming_all_are_confirmed(self):
        expected_postulate_6 = (
            "Autonomous warfare does not eliminate human command; it strictly separates "
            "high-frequency motor execution (300–400 APM via precision mechanical manipulators) "
            "from low-cadence sovereign lethal authorization (2–3 CPM via ED25519 cryptographic "
            "gates). Protected by real-time multimodal biometric fail-safes (STDFUA), the "
            "Cyber-Physical Officer drives the Kill Web with zero translation latency "
            "('I Shoot As I Think')."
        )
        hub = (self.docs / "index.html").read_text(encoding="utf-8")
        general = (self.docs / "general" / "index.html").read_text(encoding="utf-8")
        for label, html in (("hub", hub), ("general", general)):
            with self.subTest(page=label):
                self.assertEqual(html.count('class="val-card law"'), 4)
                self.assertEqual(html.count('class="val-card postulate"'), 6)
                self.assertRegex(
                    html,
                    r'POSTULATE-6: Human-Machine Symbiosis \(APM/CPM\)</div>\s*'
                    r'<span[^>]*>NOT ASSESSED</span>',
                )
                self.assertIn(expected_postulate_6, html)
        self.assertIn("6 Operational Postulates: 5/6 Verified", hub)
        self.assertIn("9 OF 10 VERIFIED (90.0%)", hub)

    def test_project_roadmap_gantt_chart(self):
        hub = (self.docs / "index.html").read_text(encoding="utf-8")
        gantt_idx = hub.find('id="project-roadmap"')
        spec_idx = hub.find("Cross-Domain Operational Spectrum")
        self.assertGreater(gantt_idx, 0)
        self.assertGreater(spec_idx, gantt_idx)

        section_end = hub.find("</section>", gantt_idx)
        section = hub[gantt_idx:section_end]
        self.assertEqual(section.count('class="gantt-row"'), 15)
        self.assertIn(f"<strong>{len(site.CASES_DATA)}/250</strong>", section)
        self.assertNotIn("http://", section)
        self.assertNotIn("https://", section)
        self.assertNotIn("detail.innerHTML", section)
        # Phase 1 milestone should not render a duplicate white milestone marker on top
        p1_row = re.search(r'<div id="gantt-p1" class="gantt-row"[^>]*>.*?(?=<div id="gantt-p2")', section, re.S)
        self.assertIsNotNone(p1_row)
        self.assertIn('class="gantt-ms-main"', p1_row.group(0))
        self.assertNotIn('class="gantt-ms"', p1_row.group(0))

        # Web release news feed replaces NEW DOCTRINAL MILESTONE and lists only GitHub Pages publication commits
        self.assertNotIn("NEW DOCTRINAL MILESTONE", hub)
        self.assertIn('id="commit-news"', hub)
        news_items = hub.count('class="commit-news-item"')
        self.assertGreater(news_items, 0)
        gh_links = re.findall(r'href="https://github\.com/sshill/UWE-concept-proof/commit/(?:[0-9a-f]{40}|gh-pages)"', hub)
        self.assertGreaterEqual(len(gh_links), news_items)
        gantt_links = re.findall(r'href="#(gantt-p\d+)" class="commit-gantt-link"', hub)
        self.assertEqual(len(gantt_links), news_items)
        hub_ids = self.pages[self.docs / "index.html"].ids
        for target_id in set(gantt_links):
            self.assertIn(target_id, hub_ids)

        # Verify pending current web release injection restores the top entry on ++ release builds
        with mock.patch.dict("os.environ", {"UWE_PENDING_RELEASE_MSG": "feat(portal): pending web release test"}):
            pending_html = site.uwe_gantt.render_commit_news(site.WORKSPACE)
        self.assertIn("https://github.com/sshill/UWE-concept-proof/commit/gh-pages", pending_html)
        self.assertIn("feat(portal): pending web release test", pending_html)

    def test_general_page_navigation_and_seo(self):
        general_path = "general/index.html"
        general_url = f"{site.BASE_URL}/{general_path}"
        general = self.pages[self.docs / general_path]
        self.assertEqual(general.canonical, [general_url])
        self.assertIn("../assets/img/image_a4868835.jpeg", general.links)
        for path, prefix in (
            ("index.html", ""),
            ("domains/index.html", "../"),
            (general_path, "../"),
        ):
            with self.subTest(page=path):
                nav = self.pages[self.docs / path].nav_links
                self.assertEqual(
                    [link["href"] for link in nav[:2]],
                    [f"{prefix}index.html", f"{prefix}{general_path}"],
                )
                self.assertEqual("active" in nav[1].get("class", "").split(), path == general_path)
                self.assertEqual(nav[1].get("aria-current"), "page" if path == general_path else None)

        ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        sitemap = ET.parse(self.docs / "sitemap.xml")
        priorities = [
            entry.findtext("s:priority", namespaces=ns)
            for entry in sitemap.findall("s:url", ns)
            if entry.findtext("s:loc", namespaces=ns) == general_url
        ]
        self.assertEqual(priorities, ["0.9"])

    def test_c4_is_not_rendered_as_a_physical_taxonomy(self):
        index_path = self.docs / "domains" / "index.html"
        index = self.pages[index_path]
        index_html = index_path.read_text(encoding="utf-8")
        c4_links = {
            f"../cases/{case['slug']}.html"
            for case in site.CASES_DATA if case["domain"] == "C4"
        }
        self.assertNotIn("c4.html", index.links)
        self.assertIn("../c4/index.html", index.links)
        self.assertFalse((self.docs / "domains" / "c4.html").exists())
        case_labels = dict(re.findall(r'href="(\.\./cases/[^"]+)"[^>]*>Case #(\d+)</a>', index_html))
        expected_labels = {
            f"../cases/{case['slug']}.html": case["id"]
            for case in site.CASES_DATA if case["domain"] != "C4"
        }
        self.assertEqual(case_labels, expected_labels)
        for path in (self.docs / "domains").glob("*.html"):
            with self.subTest(page=path.name):
                self.assertTrue(c4_links.isdisjoint(self.pages[path].links))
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

    def test_custom_domain_metadata_and_canonical_targets(self):
        base_url = "https://uwedefense.com/"
        self.assertEqual((self.docs / "CNAME").read_bytes(), b"uwedefense.com")
        robots = (self.docs / "robots.txt").read_text(encoding="utf-8")
        self.assertIn(f"Sitemap: {base_url}sitemap.xml", robots.splitlines())

        expected_sitemap = set()
        for path, page in self.pages.items():
            rel_path = path.relative_to(self.docs)
            is_redirect = rel_path.parts[0] == "c2"
            target = Path("c4", rel_path.name) if is_redirect else rel_path
            with self.subTest(page=rel_path):
                self.assertIn(self.docs / target, self.pages)
                self.assertEqual(page.canonical, [base_url + target.as_posix()])
            if not is_redirect:
                expected_sitemap.add(base_url + rel_path.as_posix())

        sitemap = ET.parse(self.docs / "sitemap.xml")
        locations = sitemap.findall(".//{http://www.sitemaps.org/schemas/sitemap/0.9}loc")
        self.assertCountEqual([location.text for location in locations], expected_sitemap)

    def test_docs_do_not_expose_legacy_domain_or_email(self):
        for docs in (self.docs, site.DOCS):
            for path in docs.rglob("*"):
                if not path.is_file():
                    continue
                with self.subTest(docs=docs, path=path.relative_to(docs)):
                    content = path.read_bytes().lower()
                    self.assertFalse(b"sshill.github.io/uwe-concept-proof" in content, "Legacy portal URL")
                    self.assertFalse(b"hillmtz@gmail.com" in content, "Legacy contact email")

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

    def test_validator_rejects_empty_benchmark_metadata(self):
        cases = copy.deepcopy(site.CASES_DATA)
        case = next(case for case in cases if case["id"] == "112")
        for field, invalid in (
            ("hal", " "), ("hal_def", ""), ("lesson", ""),
            ("advantages", []), ("vulnerabilities", [" "]),
        ):
            with self.subTest(field=field), mock.patch.dict(case, {field: invalid}):
                with self.assertRaisesRegex(ValueError, f"requires non-empty {field}"):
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
    self.assertIn('href="mailto:serhii@uwedefense.com?', consulting_html)
    self.assertIn('id="contact-email">serhii@uwedefense.com<', consulting_html)
    self.assertIn("clipboard.writeText('serhii@uwedefense.com')", consulting_html)
    self.assertIn("UWE Systems Architecture &amp; Advisory", consulting_html)
    self.assertNotIn("wartime", consulting_html.lower())
    self.assertNotIn("interdiction shield", consulting_html.lower())
    sitemap = (self.docs / "sitemap.xml").read_text(encoding="utf-8")
    self.assertIn("<priority>0.9</priority>", sitemap)

TestSiteBuild.test_consulting_extra = test_consulting_extra


def test_reference_only_notice_and_seo_safeguards(self):
    notice = "Public OSINT Abstraction Only — Reference Only / Not for Direct Deployment"
    catalog_html = (self.docs / "cases" / "index.html").read_text(encoding="utf-8")
    self.assertIn(notice, catalog_html)
    self.assertEqual(len(site.CASES_DATA), 151)
    case_files = [p for p in (self.docs / "cases").glob("*.html") if p.name != "index.html"]
    self.assertEqual(len(case_files), 151)
    for case in site.CASES_DATA:
        with self.subTest(case=case["id"]):
            case_html = (self.docs / "cases" / f"{case["slug"]}.html").read_text(encoding="utf-8")
            self.assertIn(notice, case_html)
    sitemap_path = self.docs / "sitemap.xml"
    tree = ET.parse(sitemap_path)
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    lastmods = tree.findall(".//s:lastmod", ns)
    self.assertEqual(lastmods, [])
    locs = {el.text for el in tree.findall(".//s:loc", ns)}
    expected_case_urls = {f"{site.BASE_URL}/cases/{c["slug"]}.html" for c in site.CASES_DATA}
    case_urls = {u for u in locs if u.startswith(f"{site.BASE_URL}/cases/") and not u.endswith("/index.html")}
    self.assertEqual(case_urls, expected_case_urls)
    robots = (self.docs / "robots.txt").read_text(encoding="utf-8")
    self.assertEqual(robots, f"User-agent: *\nAllow: /\nSitemap: {site.BASE_URL}/sitemap.xml\n")
    self.assertFalse((self.docs / "llms.txt").exists())
    self.assertFalse((self.docs / "Expertise").exists())


TestSiteBuild.test_reference_only_notice_and_seo_safeguards = test_reference_only_notice_and_seo_safeguards


if __name__ == "__main__":
    unittest.main()
