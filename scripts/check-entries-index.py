#!/usr/bin/env python3
"""Check the generated index of entries against the entry files.

The site build makes /entries.json, /llms-full.txt and /llms.txt from the files
in entries/, and gives each entry's page its own summary as its description.
This check reads the entry files itself and fails if the built site disagrees
with them: a different count, a missing, extra or repeated entry, a title,
address, kind or date that differs, a summary that is in the file and not in the
index, an entry listed under the wrong kind, an unpublished or draft entry that
got in, or a page whose head (description, titles, addresses, dates, and the
structured data's type, name, author, licence and containing site) does not
match its file.

It reads single-line values in the front matter (title: "...", summary: "...").
A title, summary, kind, permalink or date written over several lines is reported
as a disagreement, so that a value this check cannot read never passes unseen.

    bin/jekyll-local build
    python3 scripts/check-entries-index.py            # checks _site/
    python3 scripts/check-entries-index.py --site DIR # checks another build
    python3 scripts/check-entries-index.py --url https://langenkamp.io   # checks the live site
    python3 scripts/check-entries-index.py --strict   # also fail for an entry with no summary

Exit 0 when everything agrees, 1 when something disagrees, 2 when there is
nothing to check (no built site).
"""

import argparse
import html
import json
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE_URL = "https://langenkamp.io"
KINDS = ("glossary", "reference", "essay")


def scalar(value: str):
    value = value.strip()
    if value.startswith('"') and value.endswith('"') and len(value) > 1:
        try:
            return json.loads(value)
        except ValueError:
            return value[1:-1]
    if value.startswith("'") and value.endswith("'") and len(value) > 1:
        return value[1:-1].replace("''", "'")
    return value


def front_matter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}
    return {k: scalar(v) for k, v in re.findall(r"^([A-Za-z_]+):[ \t]*(.*)$", m.group(1), re.M)}


def config_value(key: str) -> str:
    m = re.search(r"^%s:[ \t]*(.*)$" % key, (ROOT / "_config.yml").read_text(encoding="utf-8"), re.M)
    return scalar(m.group(1)) if m else ""


def plain(text: str) -> str:
    """A summary as the build gives it to machines, reduced to what must match:
    emphasis marks and link brackets gone, quotation marks and dashes made plain."""
    text = re.sub(r"<(https?://[^>\s]+)>", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = text.replace("*", "").replace("`", "")
    for a, b in (("‘", "'"), ("’", "'"), ("“", '"'), ("”", '"'), ("–", "--"), ("—", "---"), ("…", "..."), (" ", " ")):
        text = text.replace(a, b)
    return re.sub(r"\s+", " ", text).strip()


def expected_entries():
    """What the entry files say should be published. Returns (records, held_back, no_summary, unreadable, notes)."""
    records, held_back, no_summary, unreadable, notes = {}, [], [], [], []
    for path in sorted((ROOT / "entries").glob("*.md")):
        fm = front_matter(path)
        permalink = fm.get("permalink", "")
        if "/entries/" not in permalink or permalink == "/entries/":
            continue
        if str(fm.get("published", "")).lower() == "false" or str(fm.get("draft", "")).lower() == "true":
            held_back.append(permalink)
            continue
        for key in ("title", "summary", "kind", "permalink", "date", "first_published", "last_revised"):
            if key in fm and (fm[key] in (">", "|", ">-", "|-", ">+", "|+") or (key in ("title", "summary") and fm[key] == "")):
                unreadable.append(f"{path.name}: {key} is written over several lines or is empty; this check reads single-line values only")
        if not fm.get("summary"):
            no_summary.append(path.name)
        if fm.get("date") and fm.get("first_published") and fm["date"] != fm["first_published"]:
            notes.append(f"{path.name} has date {fm['date']} and first_published {fm['first_published']}; the page and the index give {fm['date']}")
        records[SITE_URL + permalink] = {
            "file": path.name,
            "title": fm.get("title", ""),
            "kind": fm.get("kind", ""),
            "summary": fm.get("summary") or None,
            "first_published": fm.get("date") or fm.get("first_published") or None,
            "last_revised": fm.get("last_revised") or None,
        }
    return records, held_back, no_summary, unreadable, notes


class Source:
    """The built site, read from a folder or from a web address."""

    def __init__(self, site: Path = None, url: str = None):
        self.site, self.url = site, url

    def read(self, path: str) -> str:
        if self.url:
            req = urllib.request.Request(self.url.rstrip("/") + path, headers={"User-Agent": "check-entries-index"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read().decode("utf-8")
        f = self.site / path.lstrip("/")
        if path.endswith("/"):
            f = f / "index.html"
        return f.read_text(encoding="utf-8")


def meta(page: str, attr: str, name: str):
    m = re.search(r'<meta %s="%s" content="([^"]*)"' % (attr, re.escape(name)), page)
    return html.unescape(m.group(1)) if m else None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--site", default=str(ROOT / "_site"))
    ap.add_argument("--url")
    ap.add_argument("--strict", action="store_true")
    ap.add_argument("--no-pages", action="store_true", help="skip the check of each entry page's head")
    args = ap.parse_args()

    src = Source(url=args.url) if args.url else Source(site=Path(args.site))
    if not args.url and not (Path(args.site) / "entries.json").exists():
        print(f"no entries.json in {args.site}; build the site first (bin/jekyll-local build)", file=sys.stderr)
        return 2

    expected, held_back, no_summary, unreadable, notes = expected_entries()
    problems = list(unreadable)
    site_title, site_author = config_value("title"), config_value("author")

    # 1. entries.json against the entry files
    try:
        index = json.loads(src.read("/entries.json"))
    except OSError as e:  # the live site, before the index is published, or no connection
        print(f"could not read entries.json from {args.url or args.site}: {e}", file=sys.stderr)
        return 2
    except ValueError as e:
        print(f"entries.json is not valid JSON: {e}", file=sys.stderr)
        return 1
    records = index.get("entries", [])
    by_url = {r.get("url"): r for r in records}
    if index.get("count") != len(records):
        problems.append(f"entries.json says count {index.get('count')} and holds {len(records)} records")
    if len(records) != len(expected):
        problems.append(f"count: {len(expected)} published entry files, {len(records)} records in entries.json")
    if len(by_url) != len(records):
        problems.append("entries.json holds the same address more than once")
    for url in sorted(set(expected) - set(by_url)):
        problems.append(f"missing from entries.json: {url} ({expected[url]['file']})")
    for url in sorted(set(by_url) - set(expected)):
        problems.append(f"in entries.json with no published entry file: {url}")
    for held in held_back:
        if SITE_URL + held in by_url:
            problems.append(f"unpublished or draft entry in entries.json: {held}")
    for url in sorted(set(expected) & set(by_url)):
        want, got = expected[url], by_url[url]
        if plain(want["title"]) != plain(got.get("title") or ""):
            problems.append(f"{want['file']}: title is {want['title']!r} in the file and {got.get('title')!r} in entries.json")
        for field in ("kind", "first_published", "last_revised"):
            if (want[field] or None) != (got.get(field) or None):
                problems.append(f"{want['file']}: {field} is {want[field]!r} in the file and {got.get(field)!r} in entries.json")
        if want["kind"] not in KINDS:
            problems.append(f"{want['file']}: kind {want['kind']!r} is not one of {', '.join(KINDS)}")
        if want["summary"] and not got.get("summary"):
            problems.append(f"{want['file']}: the file has a summary and entries.json has none")
        elif want["summary"] and plain(want["summary"]) != plain(got["summary"]):
            problems.append(f"{want['file']}: summary differs\n    file:  {want['summary']}\n    index: {got['summary']}")
        elif not want["summary"] and got.get("summary"):
            problems.append(f"{want['file']}: entries.json has a summary the file does not")

    # 2. llms-full.txt and llms.txt against the same list
    full = src.read("/llms-full.txt")
    groups = {"essay": "Essays", "reference": "Reference entries", "glossary": "Glossary entries"}
    heading_kind = {v: k for k, v in groups.items()}
    listed, current = [], None  # (kind of the heading it sits under, label, address, rest of the line)
    stated = {}
    for line in full.split("\n"):
        h = re.match(r"^## (.+?) \((\d+)\)\s*$", line)
        if h:
            current = heading_kind.get(h.group(1))
            if current is None:
                problems.append(f"llms-full.txt has a heading this check does not know: {line.strip()}")
            else:
                stated[current] = int(h.group(2))
            continue
        m = re.match(r"^- \[(.*?)\]\((https://[^)\s]+)\)(.*)$", line)
        if m:
            listed.append((current, m.group(1), m.group(2), m.group(3)))
    lines = {}
    for kind, label, url, rest in listed:
        if url in lines:
            problems.append(f"llms-full.txt lists {url} more than once")
        lines[url] = (kind, label, rest)
    if len(listed) != len(expected):
        problems.append(f"llms-full.txt lists {len(listed)} entries; there are {len(expected)}")
    for url, want in sorted(expected.items()):
        if url not in lines:
            problems.append(f"missing from llms-full.txt: {url}")
            continue
        kind, label, rest = lines[url]
        if plain(label) != plain(want["title"]):
            problems.append(f"{want['file']}: llms-full.txt gives the title {label!r}; the file says {want['title']!r}")
        if kind != want["kind"]:
            problems.append(f"{want['file']}: listed under {groups.get(kind, 'no heading')} in llms-full.txt; its kind is {want['kind']}")
        if want["summary"] and plain(want["summary"]) != plain(rest.lstrip(": ")):
            problems.append(f"{want['file']}: summary differs in llms-full.txt")
        if not want["summary"] and rest.strip():
            problems.append(f"{want['file']}: llms-full.txt gives a summary the file does not have")
    for url in sorted(set(lines) - set(expected)):
        problems.append(f"in llms-full.txt with no published entry file: {url}")
    by_kind = {k: sum(1 for w in expected.values() if w["kind"] == k) for k in groups}
    for kind, name in groups.items():
        under = sum(1 for k, _, _, _ in listed if k == kind)
        if stated.get(kind) != by_kind[kind] or under != by_kind[kind]:
            problems.append(f"llms-full.txt: heading {name} says {stated.get(kind)} and has {under} lines; the files have {by_kind[kind]}")
    short = src.read("/llms.txt")
    if f"It has {len(expected)} entries" not in short:
        problems.append(f"llms.txt does not say 'It has {len(expected)} entries'")
    counts = f"{by_kind['essay']} essays, {by_kind['reference']} reference entries and {by_kind['glossary']} glossary entries"
    if counts not in short:
        problems.append(f"llms.txt does not say '{counts}'")
    for needed in ("/llms-full.txt", "/entries.json", "/for-assistants/", "/beginning/guide.txt"):
        if SITE_URL + needed not in short:
            problems.append(f"llms.txt does not name {needed}")
    for key, want_value in (("name", site_title), ("author", site_author), ("count", len(expected)), ("url", SITE_URL + "/"),
                            ("license", "https://creativecommons.org/licenses/by-nc/4.0/"), ("how_to_cite", SITE_URL + "/for-assistants/")):
        if index.get(key) != want_value:
            problems.append(f"entries.json: {key} is {index.get(key)!r}, expected {want_value!r}")

    # 3. each entry page's head against its file
    pages = 0
    if not args.no_pages:
        for url, want in sorted(expected.items()):
            if not want["summary"]:
                continue  # an entry with no summary keeps the site's description
            try:
                page = src.read(url[len(SITE_URL):])
            except Exception as e:
                problems.append(f"{want['file']}: page not readable ({e})")
                continue
            pages += 1
            for attr, name in (("name", "description"), ("property", "og:description")):
                got = meta(page, attr, name)
                if got is None or plain(got) != plain(want["summary"]):
                    problems.append(f"{want['file']}: page {name} is not the entry's summary: {got!r}")
            for attr, name in (("property", "og:title"), ("property", "twitter:title")):
                if plain(meta(page, attr, name) or "") != plain(want["title"]):
                    problems.append(f"{want['file']}: page {name} is {meta(page, attr, name)!r}; the file's title is {want['title']!r}")
            tm = re.search(r"<title>(.*?)</title>", page, re.S)
            if not tm or plain(html.unescape(tm.group(1))) != plain(f"{want['title']} | {site_title}"):
                problems.append(f"{want['file']}: page title is {tm.group(1) if tm else None!r}")
            cm = re.search(r'<link rel="canonical" href="([^"]*)"', page)
            if not cm or cm.group(1) != url or meta(page, "property", "og:url") != url:
                problems.append(f"{want['file']}: canonical address or og:url is not {url}")
            if (meta(page, "property", "article:modified_time") or None) != want["last_revised"]:
                problems.append(f"{want['file']}: page modified date {meta(page, 'property', 'article:modified_time')!r}, file last_revised {want['last_revised']!r}")
            if (meta(page, "property", "article:published_time") or None) != want["first_published"]:
                problems.append(f"{want['file']}: page published date {meta(page, 'property', 'article:published_time')!r}, file {want['first_published']!r}")
            m = re.search(r'<script type="application/ld\+json">\s*(.*?)\s*</script>', page, re.S)
            try:
                data = json.loads(m.group(1))
            except Exception:
                problems.append(f"{want['file']}: structured data missing or not valid JSON")
                continue
            want_type = "DefinedTerm" if want["kind"] == "glossary" else "Article"
            if data.get("@type") != want_type:
                problems.append(f"{want['file']}: structured data type {data.get('@type')!r}, expected {want_type} for kind {want['kind']}")
            work = data.get("mainEntityOfPage", {}) if want_type == "DefinedTerm" else data
            if plain(data.get("description", "")) != plain(want["summary"]):
                problems.append(f"{want['file']}: structured data description is not the entry's summary")
            if work.get("dateModified") != want["last_revised"] or work.get("datePublished") != want["first_published"]:
                problems.append(f"{want['file']}: structured data dates {work.get('datePublished')!r}, {work.get('dateModified')!r}; file {want['first_published']!r}, {want['last_revised']!r}")
            if work.get("license") != "https://creativecommons.org/licenses/by-nc/4.0/":
                problems.append(f"{want['file']}: structured data does not give the licence")
            if plain(data.get("name") or "") != plain(want["title"]) or data.get("url") != url:
                problems.append(f"{want['file']}: structured data name or address ({data.get('name')!r}, {data.get('url')!r}) is not the file's")
            if (work.get("author") or {}).get("@type") != "Person" or (work.get("author") or {}).get("name") != site_author:
                problems.append(f"{want['file']}: structured data author is {work.get('author')!r}, expected the site's author")
            part = work.get("isPartOf") or {}
            if part.get("@type") != "WebSite" or part.get("name") != site_title or part.get("url") != SITE_URL + "/":
                problems.append(f"{want['file']}: structured data does not name the site as the containing work: {part!r}")
            want_genre = {"glossary": "Glossary entry", "essay": "Essay", "reference": "Reference entry"}[want["kind"]] if want["kind"] in KINDS else None
            if work.get("genre") != want_genre:
                problems.append(f"{want['file']}: structured data genre is {work.get('genre')!r} for kind {want['kind']}")
            if plain(work.get("description") or "") != plain(want["summary"]) or work.get("url") != url:
                problems.append(f"{want['file']}: the described page's description or address is not the file's")
            if want_type == "DefinedTerm":
                term_set = data.get("inDefinedTermSet") or {}
                if data.get("@id") != url + "#term" or term_set.get("@type") != "DefinedTermSet" or term_set.get("name") != site_title:
                    problems.append(f"{want['file']}: defined term is not tied to the Dictionary: {data.get('@id')!r}, {term_set!r}")
                if work.get("@type") != "WebPage" or work.get("@id") != url or plain(work.get("name") or "") != plain(want["title"]):
                    problems.append(f"{want['file']}: the term's page is not described as this page")
            else:
                if plain(data.get("headline") or "") != plain(want["title"]) or (data.get("mainEntityOfPage") or {}).get("@id") != url:
                    problems.append(f"{want['file']}: article headline or page address is not the file's")

    where = args.url or args.site
    for name in no_summary:
        print(f"note: {name} has no summary; its page keeps the site's description and its index record has none")
    for note in notes:
        print("note: " + note)
    if args.strict and no_summary:
        problems.append(f"{len(no_summary)} published entries have no summary (--strict)")
    if problems:
        print(f"\n{len(problems)} disagreement(s) between the entry files and {where}:", file=sys.stderr)
        for p in problems:
            print("  - " + p, file=sys.stderr)
        return 1
    print(f"index agrees with the entry files: {len(expected)} entries in entries.json and llms-full.txt, "
          f"{pages} page heads checked, {len(held_back)} held back, {len(no_summary)} without a summary ({where})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
