"""Run offline with python -m unittest discover -s tests."""

from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from urllib.error import HTTPError
from urllib.parse import parse_qs, urlsplit

from scripts import update_contributions as directory


BEFORE = """## Open source

**Manually featured work**

<details>
<summary>1 merged pull requests across 1 public repositories</summary>

| Repository | Merged pull requests |
| --- | --- |
| <img src="./assets/icons/example.svg" alt="" width="22" align="middle"/> &nbsp; [example](https://github.com/example/example) | [#1](https://github.com/example/example/pull/1 "Original title") |

[Live search](https://github.com/search?q=test) · <sub>January 1, 2025. Includes AI-assisted work.</sub>

</details>

## Other projects

Leave everything else alone.
"""
TODAY = date(2026, 3, 4)


def pull(number, repo="example/example"):
    url = f"https://github.com/{repo}/pull/{number}"
    base = {"full_name": repo, "private": False, "visibility": "public"}
    return {
        "number": number, "html_url": url, "repository_url": f"https://api.github.com/repos/{repo}",
        "user": {"login": directory.AUTHOR}, "state": "closed", "author_association": "CONTRIBUTOR",
        "title": 'untrusted | <img> " ](https://invalid.example) \n contact@example.invalid',
        "body": "never include free text", "merged": True, "merged_at": "2026-02-02T12:00:00Z",
        "pull_request": {"html_url": url, "merged_at": "2026-02-02T12:00:00Z"},
        "base": {"repo": base},
    }


def page(*items):
    return {"total_count": len(items), "incomplete_results": False, "items": list(items)}


def serve(*pages, verify=None):
    def fetch(path):
        if path.startswith("/search/issues?"):
            params = parse_qs(urlsplit(path).query)
            if params["q"] != [directory.QUERY]:
                raise AssertionError("Unexpected search")
            return pages[int(params["page"][0])-1]
        if verify:
            return verify(path)
        return next(item for response in pages for item in response["items"]
                    if path == f'/repos/{item["base"]["repo"]["full_name"]}/pulls/{item["number"]}')
    return fetch


class DirectoryTests(unittest.TestCase):
    def test_additions_preserve_layout_and_are_idempotent(self):
        fetch = serve(page(pull(1), pull(2), pull(7, "example/__repo__"), pull(3)))
        result = directory.update(BEFORE, fetch, TODAY)
        self.assertIn("4 merged pull requests across 2 public repositories", result)
        self.assertIn("March 4, 2026. Includes AI-assisted work.", result)
        self.assertIn('assets/icons/example.svg', result)
        self.assertIn('"Original title"', result)
        self.assertIn('[&#95;&#95;repo&#95;&#95;](https://github.com/example/__repo__)', result)
        self.assertIn('[#7](https://github.com/example/__repo__/pull/7)', result)
        self.assertLess(result.index("[#3]"), result.index("[#2]"))
        self.assertTrue(result.startswith(BEFORE.split("<summary>")[0]))
        self.assertTrue(result.endswith(BEFORE[BEFORE.index("</details>"):]))
        for forbidden in ("untrusted", "invalid.example", "contact@", "free text"):
            self.assertNotIn(forbidden, result)
        self.assertEqual(result, directory.update(result, fetch, date(2027, 1, 1)))

    def test_real_file_updates_once_and_keeps_line_endings(self):
        with TemporaryDirectory(dir=Path(__file__).parent) as folder:
            path = Path(folder) / "README.md"
            path.write_bytes(BEFORE.replace("\n", "\r\n").encode())
            fetch = serve(page(pull(1), pull(2)))
            self.assertTrue(directory.refresh(path, fetch))
            after = path.read_bytes()
            self.assertIn(b"2 merged pull requests across 1 public repositories", after)
            self.assertNotIn(b"\n", after.replace(b"\r\n", b""))
            with patch.object(directory, "NamedTemporaryFile", side_effect=AssertionError):
                self.assertFalse(directory.refresh(path, fetch))
            self.assertEqual(after, path.read_bytes())

    def test_complete_pagination_and_org_filter(self):
        first = [pull(i) for i in range(1, 101)]
        last = pull(101)
        last["author_association"] = "MEMBER"
        fetch = serve(dict(page(*first), total_count=101), dict(page(last), total_count=101))
        self.assertEqual(directory.search(fetch), {("example/example", i) for i in range(1, 101)})

    def test_incomplete_duplicate_missing_or_changing_results(self):
        for response in (dict(page(pull(1)), incomplete_results=True),
                         dict(page(pull(1)), total_count=2), dict(page(pull(1)), total_count=1001),
                         page(pull(1), pull(1)), page(), page(pull(2))):
            with self.assertRaises(ValueError):
                directory.update(BEFORE, serve(response), TODAY)
        with patch.object(directory, "PER_PAGE", 1), self.assertRaises(ValueError):
            directory.search(serve(dict(page(pull(1)), total_count=2), page(pull(2))))

    def test_untrusted_search_fields(self):
        for bad in (pull(2, "raminoodle733/local"), pull(2, "a2-OzOLL/tools"),
                    pull(2, "example/.."), pull(2, "org/evil](bad)"),
                    dict(pull(2), private=True), dict(pull(2), number=True),
                    dict(pull(2), user={"login": "other"}), dict(pull(2), state="open"),
                    dict(pull(2), html_url="https://github.com.invalid/example/example/pull/2"),
                    dict(pull(2), repository_url="https://api.github.com/repos/wrong/repo")):
            with self.assertRaises(ValueError):
                directory.update(BEFORE, serve(page(pull(1), bad)), TODAY)
        bad = pull(2)
        bad["pull_request"]["merged_at"] = None
        with self.assertRaises(ValueError):
            directory.search(serve(page(bad)))

    def test_public_base_and_merge_must_be_confirmed(self):
        private = pull(2)
        private["base"]["repo"]["private"] = True
        internal = pull(2)
        internal["base"]["repo"]["visibility"] = "internal"
        for invalid in (private, internal, pull(2, "example/different"),
                        dict(pull(2), merged=False), dict(pull(2), author_association="MEMBER")):
            with self.assertRaises(ValueError):
                directory.update(BEFORE, serve(page(pull(1), pull(2)), verify=lambda _: invalid), TODAY)

    def test_failed_verification_never_replaces_file(self):
        def limited(_):
            raise HTTPError("https://api.github.com", 429, "Rate limit", {}, None)

        with TemporaryDirectory(dir=Path(__file__).parent) as folder:
            path = Path(folder) / "README.md"
            path.write_bytes(BEFORE.encode())
            for fetch in (limited, serve(page(pull(1), pull(2)), verify=limited),
                          serve(dict(page(pull(1)), incomplete_results=True))):
                with self.assertRaises((HTTPError, ValueError)):
                    directory.refresh(path, fetch)
                self.assertEqual(path.read_bytes(), BEFORE.encode())
                self.assertEqual(list(path.parent.iterdir()), [path])

    def test_unexpected_manual_edits_fail_closed(self):
        for invalid in (BEFORE + BEFORE, BEFORE.replace("Original title", 'broken"'),
                        BEFORE.replace("1 merged", "8 merged"), BEFORE.replace("Live search", "Browse")):
            with self.assertRaises(ValueError):
                directory.update(invalid, serve(page(pull(1))), TODAY)


if __name__ == "__main__":
    unittest.main()
