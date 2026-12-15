import re
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urldefrag, urlsplit

ROOT = Path(__file__).resolve().parents[1]
HTML_FILES = [ROOT / "index.html"] + sorted((ROOT / "projects").glob("*.html"))


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []
        self.ids = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.tags.append((tag, attrs))
        if "id" in attrs:
            self.ids.append(attrs["id"])


def parse(path):
    parser = PageParser()
    parser.feed(path.read_text())
    return parser


PARSED = {path: parse(path) for path in HTML_FILES}


class StaticIntegrityTests(unittest.TestCase):
    def test_local_references_exist(self):
        missing = []
        for path, page in PARSED.items():
            for tag, attrs in page.tags:
                for attr in ("src", "href", "content"):
                    value = attrs.get(attr)
                    if not value or value.startswith(("http", "mailto:", "tel:", "data:", "javascript:", "#")):
                        continue
                    if attr == "content" and not value.startswith(("/", "./", "../")):
                        continue
                    clean, _ = urldefrag(value)
                    clean = urlsplit(clean).path
                    if not clean or not Path(clean).suffix:
                        continue
                    target = ROOT / clean.lstrip("/") if value.startswith("/") else (path.parent / clean).resolve()
                    if not target.exists():
                        missing.append(f"{path.name}: {attr}={value}")
        self.assertEqual([], missing)

    def test_fragments_resolve_in_target_documents(self):
        missing = []
        for path, page in PARSED.items():
            for tag, attrs in page.tags:
                href = attrs.get("href", "")
                if not href or "#" not in href or href.startswith(("http", "mailto:", "tel:")):
                    continue
                file_part, fragment = urldefrag(href)
                if not fragment:
                    continue
                target = path if not file_part else (path.parent / file_part).resolve()
                if target.suffix != ".html":
                    continue
                if fragment not in PARSED.get(target, parse(target)).ids:
                    missing.append(f"{path.name}: {href}")
        self.assertEqual([], missing)

    def test_no_duplicate_ids(self):
        for path, page in PARSED.items():
            duplicates = sorted({item for item in page.ids if page.ids.count(item) > 1})
            self.assertEqual([], duplicates, path.name)

    def test_semantic_main_and_skip_link_exist(self):
        for path, page in PARSED.items():
            mains = [attrs for tag, attrs in page.tags if tag == "main"]
            self.assertEqual(1, len(mains), path.name)
            self.assertIn("id", mains[0], path.name)
            skip_targets = [attrs.get("href") for tag, attrs in page.tags if tag == "a" and "skip-link" in attrs.get("class", "")]
            self.assertIn("#main-content", skip_targets, path.name)

    def test_external_blank_links_are_isolated(self):
        offenders = []
        for path, page in PARSED.items():
            for tag, attrs in page.tags:
                if tag == "a" and attrs.get("target") == "_blank":
                    rel = attrs.get("rel", "")
                    if "noopener" not in rel or "noreferrer" not in rel:
                        offenders.append(f"{path.name}: {attrs.get('href')}")
        self.assertEqual([], offenders)

    def test_homepage_keyboard_and_form_accessibility(self):
        page = PARSED[ROOT / "index.html"]
        buttons = [attrs for tag, attrs in page.tags if tag == "button" and attrs.get("id") == "hamburger"]
        self.assertEqual(1, len(buttons))
        self.assertEqual("false", buttons[0].get("aria-expanded"))
        self.assertEqual("primary-navigation", buttons[0].get("aria-controls"))
        self.assertIn("primary-navigation", page.ids)

        ids = set(page.ids)
        labels = [attrs.get("for") for tag, attrs in page.tags if tag == "label"]
        for expected in ("contact-name", "contact-email", "contact-subject", "contact-message"):
            self.assertIn(expected, labels)
            self.assertIn(expected, ids)

    def test_metadata_and_social_assets_exist(self):
        self.assertTrue((ROOT / "assets/images/og-image.jpg").is_file())
        for path, page in PARSED.items():
            html = path.read_text()
            self.assertIn('rel="canonical"', html, path.name)
            self.assertIn('property="og:title"', html, path.name)
            self.assertIn('name="twitter:card"', html, path.name)

    def test_generated_debug_artifacts_are_not_public(self):
        self.assertFalse((ROOT / ".playwright-mcp").exists())

    def test_dimensioned_raminox_images_remain_intrinsically_responsive(self):
        css = (ROOT / "projects/project-page.css").read_text()
        for selector in (".hero-visual img", ".overview-visual img", ".pcb-gallery img"):
            match = re.search(re.escape(selector) + r"\s*\{([^}]*)\}", css)
            self.assertIsNotNone(match, selector)
            self.assertIn("height: auto", match.group(1), selector)

    def test_copy_email_success_is_announced_to_screen_readers(self):
        html = (ROOT / "index.html").read_text()
        script = (ROOT / "script.js").read_text()
        self.assertIn('id="copyEmailStatus"', html)
        self.assertIn('aria-live="polite"', html)
        self.assertIn("Email address copied to clipboard.", script)


    def test_stylesheet_comments_are_balanced(self):
        css = (ROOT / "style.css").read_text()
        self.assertEqual(css.count("/*"), css.count("*/"))



if __name__ == "__main__":
    unittest.main()
