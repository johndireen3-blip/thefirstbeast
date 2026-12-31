#!/usr/bin/env python3
"""Keep the dates in apps/web/public/sitemap.xml true: each page's <lastmod> is the day its own source last changed.

Run from the repository root before every build:  python3 tools/sitemap_dates.py

A page's own source is its route file plus every file under src/components or src/data that only that page
imports (followed through imports). Files shared by several pages (the Fathers section, chapter navigation,
the topic template) are left out, so a change to a shared part does not re-date every page.

apps/web/lastmod.json keeps a fingerprint and a date for each page. A page whose fingerprint has changed gets
today's date; the rest keep theirs. Commit lastmod.json and sitemap.xml with every change. Pages are still added
to the sitemap by hand; a new page gets today's date on the first run after it is added.

`--seed` (used once, Dec 31, 2026) takes the dates from the git history instead of today; it needs a full clone.
"""
import collections, datetime, hashlib, json, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
WEB = ROOT / "apps" / "web"
SRC, SITEMAP, MANIFEST = WEB / "src", WEB / "public" / "sitemap.xml", WEB / "lastmod.json"
ORIGIN = "https://thelambsvictory.org"
TODAY = datetime.date.today().isoformat()

def routes():
    out = {}
    for m in re.finditer(r"(?:index\('([^']+)'\)|route\('([^']+)',\s*'([^']+)'\))", (SRC / "routes.ts").read_text()):
        out["/" if m.group(1) else "/" + m.group(2)] = SRC / (m.group(1) or m.group(3))
    return out

def resolve(spec):
    p = SRC / spec[2:]
    for c in (p, p.with_suffix(".tsx"), p.with_suffix(".ts"), p / "index.tsx", p / "index.ts"):
        if c.is_file():
            return c

def closure(f, seen):
    for spec in re.findall(r"from\s+'(@/(?:components|data)/[^']+)'", f.read_text()):
        r = resolve(spec)
        if r and r not in seen:
            seen.add(r)
            closure(r, seen)
    return seen

def own_files():
    pages = {path: closure(f, {f}) for path, f in routes().items()}
    use = collections.Counter(x for files in pages.values() for x in files)
    return {path: sorted(x for x in files if use[x] == 1) for path, files in pages.items()}

def fingerprint(files):
    h = hashlib.md5()
    for f in files:
        h.update(str(f.relative_to(SRC)).encode() + b"\0" + f.read_bytes() + b"\0")
    return h.hexdigest()

def git_date(files):
    return subprocess.run(["git", "-C", str(ROOT), "log", "-1", "--format=%ad", "--date=short", "--"] + [str(f) for f in files],
                          capture_output=True, text=True, check=True).stdout.strip()

def main():
    seed = "--seed" in sys.argv
    old = json.loads(MANIFEST.read_text()) if MANIFEST.exists() else {}
    new, changed = {}, []
    for path, files in own_files().items():
        sha = fingerprint(files)
        was = old.get(path, {})
        if seed:
            date = git_date(files)
        elif was.get("sha") == sha:
            date = was["date"]
        else:
            date = TODAY
            changed.append(path)
        new[path] = {"sha": sha, "date": date}
    MANIFEST.write_text(json.dumps(new, indent=1, sort_keys=True) + "\n")

    missing = []
    def redate(m):
        path = m.group(2)[len(ORIGIN):] or "/"
        if path not in new:
            missing.append(path)
            return m.group(0)
        return f"{m.group(1)}{m.group(2)}{m.group(3)}{new[path]['date']}{m.group(5)}"
    xml = SITEMAP.read_text()
    xml2 = re.sub(r"(<loc>)([^<]+)(</loc>\s*<lastmod>)([^<]*)(</lastmod>)", redate, xml)
    SITEMAP.write_text(xml2)
    listed = set(re.findall(r"<loc>" + re.escape(ORIGIN) + r"([^<]*)</loc>", xml))
    print(f"{len(new)} pages; re-dated today: {', '.join(changed) or 'none'}")
    if missing:
        print("in the sitemap but not in routes.ts (left as they were):", ", ".join(missing))
    unlisted = sorted(p for p in new if (p if p != "/" else "/") not in listed and p.rstrip("/") not in listed)
    if unlisted:
        print("in routes.ts but not in the sitemap:", ", ".join(unlisted))

if __name__ == "__main__":
    main()
