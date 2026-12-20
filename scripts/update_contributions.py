"""Refresh only the public PR directory in README.md. No credentials required."""

from datetime import datetime, timezone
import json
from pathlib import Path
import re
import sys
from tempfile import NamedTemporaryFile
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

AUTHOR = "RamiNoodle733"
EXCLUDED = {AUTHOR.lower(), "a2-ozoll"}
QUERY = f"is:pr is:public author:{AUTHOR} is:merged -user:{AUTHOR} -org:A2-OZOLL"
PER_PAGE = 100
REPO = r"[a-zA-Z0-9][a-zA-Z0-9-]{0,38}/[a-zA-Z0-9_.-]{1,100}"
SUMMARY = re.compile(r"<summary>(\d+) merged pull requests across (\d+) public repositories</summary>")
ROW = re.compile(
    rf'\| <img src="\./assets/[\w./-]+" alt="" width="22" align="middle"/> &nbsp; '
    rf'\[((?:[\w.-]|&#95;)+)\]\(https://github\.com/({REPO})\) \| (.+) \|'
)
LINK = re.compile(rf'\[#([1-9]\d*)\]\(https://github\.com/({REPO})/pull/\1(?: "[^"\r\n]*")?\)')
FOOTER = re.compile(r'(\[Live search\]\(https://github\.com/search\?[^)]+\) · <sub>)'
                    r'[A-Z][a-z]+ \d{1,2}, \d{4}(\. Includes AI-assisted work\.</sub>)')


def require(condition):
    if not condition:
        raise ValueError("Unexpected or incomplete public contribution data")


def api(path):
    # Anonymous by design, even when the caller's gh session has private access.
    url = "https://api.github.com" + path
    request = Request(url, headers={"User-Agent": "public-profile-directory",
                                    "Accept": "application/vnd.github+json"})
    with urlopen(request, timeout=20) as response:
        require(response.status == 200 and response.url == url)
        return json.load(response)


def identity(item):
    """Only an allowlisted canonical target and a positive integer may reach Markdown."""
    number = item["number"]
    require(type(number) is int and number > 0)
    match = re.fullmatch(rf"https://github\.com/({REPO})/pull/{number}", item["html_url"])
    require(match and item["user"]["login"].lower() == AUTHOR.lower())
    repo = match[1]
    owner, name = repo.split("/")
    require(name not in {".", ".."} and item["state"] == "closed")
    require(owner.lower() not in EXCLUDED and item.get("private", False) is False)
    return repo, number


def search(fetch):
    found = {}
    page = 1
    total = None
    while True:
        args = urlencode(dict(q=QUERY, sort="created", order="asc", per_page=PER_PAGE, page=page))
        data = fetch("/search/issues?" + args)
        count = data["total_count"]
        # GitHub search exposes at most 1,000 hits. Never publish a truncated subset.
        require(data["incomplete_results"] is False and type(count) is int and 0 < count <= 1000)
        require(total is None or total == count)
        total = count
        items = data["items"]
        require(isinstance(items, list) and len(items) == min(PER_PAGE, total - len(found)))
        for item in items:
            repo, number = identity(item)
            pr = item["pull_request"]
            require(pr["merged_at"] and pr["html_url"] == item["html_url"])
            require(item["repository_url"] == f"https://api.github.com/repos/{repo}")
            key = (repo.lower(), number)
            require(key not in found)
            # Exclude PRs made as a member of the owning organization.
            found[key] = None if item["author_association"] in {"OWNER", "MEMBER"} else repo
        if len(found) == total:
            return {(repo, number) for (_, number), repo in found.items() if repo}
        page += 1


def verify_new(fetch, repo, number):
    # Double-check the public base independently before publishing any new URL.
    pr = fetch(f"/repos/{repo}/pulls/{number}")
    require(identity(pr) == (repo, number) and pr["merged"] is True and pr["merged_at"])
    base = pr["base"]["repo"]
    require(base["full_name"] == repo and base["private"] is False and base["visibility"] == "public")
    require(pr["author_association"] not in {"OWNER", "MEMBER"})


def update(text, fetch, today):
    newline = "\r\n" if "\r\n" in text else "\n"
    lines = text.split(newline)
    start, = [i for i, line in enumerate(lines) if SUMMARY.fullmatch(line)]
    end, = [i for i, line in enumerate(lines) if FOOTER.fullmatch(line)]
    require(lines.index("## Open source") < start < end < lines.index("## Other projects"))
    require(lines[start-1] == "<details>" and lines[end+1:end+3] == ["", "</details>"])
    require(lines[start+1:start+4] == ["", "| Repository | Merged pull requests |", "| --- | --- |"])
    require(lines[end-1] == "")
    positions = {}
    existing = set()
    for i in range(start+4, end-1):
        row = ROW.fullmatch(lines[i])
        require(row and row[1].replace("&#95;", "_") == row[2].split("/")[1] and row[2] not in positions)
        positions[row[2]] = i
        for part in row[3].split(" · "):
            link = LINK.fullmatch(part)
            require(link and link[2] == row[2])
            key = (link[2], int(link[1]))
            require(key not in existing)
            existing.add(key)
    require(SUMMARY.fullmatch(lines[start]).groups() == (str(len(existing)), str(len(positions))))

    public = search(fetch)
    # A disappearance can be index lag, a transfer or a visibility change.
    # Require review instead of silently deleting curated history or relinking it.
    require(existing <= public)
    if public == existing:
        return text

    additions = {}
    for repo, number in sorted(public - existing, key=lambda p: (p[0].lower(), -p[1])):
        verify_new(fetch, repo, number)
        # Existing hand-reviewed tooltips stay untouched. Never copy remote free text.
        additions.setdefault(repo, []).append(f"[#{number}](https://github.com/{repo}/pull/{number})")
    rows = []
    for repo, links in additions.items():
        if repo in positions:
            i = positions[repo]
            prefix, prior = lines[i].rsplit(" | ", 1)
            lines[i] = prefix + " | " + " · ".join(links) + " · " + prior
        else:
            label = repo.split("/")[1].replace("_", "&#95;")
            rows.append('| <img src="./assets/identity/code.svg" alt="" width="22" align="middle"/> '
                        f'&nbsp; [{label}](https://github.com/{repo}) | {" · ".join(links)} |')
    lines[start] = (f"<summary>{len(public)} merged pull requests across "
                    f"{len(positions)+len(rows)} public repositories</summary>")
    footer = FOOTER.fullmatch(lines[end])
    lines[end] = f"{footer[1]}{today:%B} {today.day}, {today.year}{footer[2]}"
    lines[end-1:end-1] = rows
    return newline.join(lines)


def refresh(path, fetch=api):
    original = path.read_bytes()
    result = update(original.decode("utf-8"), fetch, datetime.now(timezone.utc).date()).encode("utf-8")
    if result == original:
        return False
    with NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
        temporary = Path(tmp.name)
        try:
            tmp.write(result)
            tmp.close()
            temporary.chmod(path.stat().st_mode)
            require(path.read_bytes() == original)
            temporary.replace(path)
        finally:
            temporary.unlink(missing_ok=True)
    return True


if __name__ == "__main__":
    try:
        changed = refresh(Path(__file__).resolve().parents[1] / "README.md")
    except HTTPError as error:
        # Leave the last good version for the next scheduled run. Never log API bodies.
        sys.exit(f"GitHub returned HTTP {error.code}. Public directory unchanged.")
    except (OSError, ValueError, TypeError, KeyError, AttributeError, IndexError):
        sys.exit("Check GitHub availability, directory layout and prior public links. README unchanged.")
    print("Updated public contributions." if changed else "Public contributions unchanged.")
