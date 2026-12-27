"""Publish the Net Liquidity dashboard to zembihf.xyz -> Research -> Liquidity Dashboard.

    python3 build.py                    # refresh the data and rebuild dist/index.html
    python3 deploy_site.py --dry-run    # show what would change, upload nothing
    python3 deploy_site.py              # back up, upload, invalidate CloudFront

The site is a static Next.js export in S3 (s3bucketmz/veerock-site/static) behind CloudFront;
the live files are the newest code (see WebsiteOrganizer/README.md). This script:
  1. uploads dist/index.html to research/liquidity/index.html (also reachable at /research/liquidity/);
  2. the first time only, adds the "Liquidity Dashboard" tab to the Research page. The tab list and
     the tab -> content switch live in the client chunk _next/static/chunks/app/research/page-<hash>.js,
     which is cached as immutable, so the patched copy gets a new name and every page that loads the
     old one is pointed at it. The server-rendered tab row in research/index.html gets the same button
     so hydration matches. The tab shows the page in the same auto-height iframe the other tabs use.
  3. uploads the archive (dist/archive.html and archive/<year>/*.html) next to the page, only files that changed;
  4. the first time only, gives the tab the same "Latest Report | Archives" buttons, with year and month tiles, as
     the Cycle Analyzer tab. The component is a copy of that tab's own, pointed at our pages, so it looks the same.
Steps 2 and 4 are one patch of the chunk (patch_chunk). A weekly data refresh therefore only does step 1.

Every overwritten file is first copied to veerock-site/backups/<UTC>-veerock-site-static-<path>.
Credentials: AWS_Key / AWS_Pass.
"""
import concurrent.futures as cf
import glob
import hashlib
import os
import re
import sys
import time
from datetime import datetime, timezone

BUCKET, ROOT, DIST = "s3bucketmz", "veerock-site/static/", "E15IJW4438D21G"
HERE = os.path.dirname(os.path.abspath(__file__))
PAGE_KEY = "research/liquidity/index.html"
CHUNK_RE = re.compile(r"static/chunks/app/research/page-[0-9a-f]{16}\.js")

TAB_OLD = '{id:"cycle-analyzer",label:"Cycle Analyzer",eyebrow:"Research",blurb:"DM+EM cycle clock, mean reversion and FX/curve trades."}'
TAB_NEW = TAB_OLD + ',{id:"liquidity-dashboard",label:"Liquidity Dashboard",eyebrow:"Research",blurb:"Net liquidity, its regimes and what drives them."}'
SW_OLD = '"cycle-analyzer"===e?(0,s.jsx)(w,{}):'
SW_NEW = SW_OLD + '"liquidity-dashboard"===e?(0,s.jsx)(d,{src:"/research/liquidity/index.html"}):'
ARC_NAME = "LiqArchive"
ARC_SW_OLD = '"liquidity-dashboard"===e?(0,s.jsx)(d,{src:"/research/liquidity/index.html"}):'
ARC_SW_NEW = '"liquidity-dashboard"===e?(0,s.jsx)(' + ARC_NAME + ',{}):'
ARC_BLURB = ("What moves net liquidity, which regime it is in and what comes next. Past editions, rebuilt only from "
             "what was public at the time, are in the Archives.")
BTN_OFF = "px-3.5 py-1.5 rounded-full text-[13px] font-medium border transition-colors whitespace-nowrap border-transparent text-vr-muted hover:border-vr-border hover:text-vr-text"
BTN_OLD = f'<button class="{BTN_OFF}">Cycle Analyzer</button>'
BTN_NEW = BTN_OLD + f'<button class="{BTN_OFF}">Liquidity Dashboard</button>'


def patch_chunk(js):
    """The Research chunk with our tab and its Archives buttons. Returns js unchanged if both are there already."""
    if "liquidity-dashboard" not in js:
        assert js.count(TAB_OLD) == 1 and js.count(SW_OLD) == 1, "Research chunk changed: tab list or switch not found once"
        js = js.replace(TAB_OLD, TAB_NEW).replace(SW_OLD, SW_NEW)
    if ARC_NAME not in js:
        assert js.count(ARC_SW_OLD) == 1, "Research chunk changed: our tab's switch not found once"
        name = re.search(r'"cycle-analyzer"===e\?\(0,s\.jsx\)\((\w+),\{\}\)', js).group(1)      # the Cycle Analyzer component
        start = js.index(f"function {name}(){{")
        src = js[start:re.compile(r"function \w+\(").search(js, start + 9).start()]
        assert src.endswith("}") and src.count("{") == src.count("}"), "Cycle Analyzer component not cut out cleanly"
        new = src
        for a, b in [(f"function {name}(", f"function {ARC_NAME}("),
                     ('"/research/cycle/index.html"', '"/research/liquidity/archive.html"'),
                     ('"/research/cycle/latest.html"', '"/research/liquidity/index.html"'),
                     ('"/research/cycle/".concat(', '"/research/liquidity/".concat('),
                     ('children:"Cycle Analyzer"', 'children:"Liquidity Dashboard"')]:
            assert new.count(a) == 1, "Cycle Analyzer component changed: " + a
            new = new.replace(a, b)
        new, n = re.subn(r'(max-w-2xl leading-relaxed",children:)"[^"]*"', lambda m: m.group(1) + '"' + ARC_BLURB + '"', new)
        assert n == 1 and "ycle" not in new, "Cycle Analyzer component changed: text left over"
        js = js.replace(src, src + new).replace(ARC_SW_OLD, ARC_SW_NEW)
    return js


def archive_files():
    """{key on the site: local file} for the list page and every archived edition."""
    out = {"research/liquidity/archive.html": os.path.join(HERE, "dist", "archive.html")}
    for f in sorted(glob.glob(os.path.join(HERE, "archive", "20[0-9][0-9]", "*.html"))):
        out["research/liquidity/" + os.path.relpath(f, HERE).replace(os.sep, "/")] = f
    return out


def main():
    import boto3
    dry = "--dry-run" in sys.argv
    ses = boto3.session.Session(aws_access_key_id=os.environ["AWS_Key"], aws_secret_access_key=os.environ["AWS_Pass"])
    s3 = ses.client("s3")
    ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")

    def get(k):
        o = s3.get_object(Bucket=BUCKET, Key=ROOT + k)
        return o["Body"].read().decode("utf-8"), o.get("ContentType"), o.get("CacheControl")

    def exists(k):
        return "Contents" in s3.list_objects_v2(Bucket=BUCKET, Prefix=ROOT + k, MaxKeys=1)

    def put(k, body, ctype, cache, backup):
        print(("would upload " if dry else "upload ") + k, f"({len(body) // 1024} KB)")
        if dry:
            return
        if backup:
            s3.copy_object(Bucket=BUCKET, CopySource={"Bucket": BUCKET, "Key": ROOT + k},
                           Key=f"veerock-site/backups/{ts}-veerock-site-static-{k.replace('/', '-')}")
        s3.put_object(Bucket=BUCKET, Key=ROOT + k, Body=body.encode("utf-8"), ContentType=ctype, CacheControl=cache)

    # 1. the dashboard page
    page = open(os.path.join(HERE, "dist", "index.html")).read()
    assert "/*__DATA__*/" not in page and "Net Liquidity Dashboard" in page, "run build.py first"
    put(PAGE_KEY, page, "text/html; charset=utf-8", "public, max-age=60, must-revalidate", backup=exists(PAGE_KEY))

    # 2. the archive, before the buttons that lead to it
    etags = {o["Key"][len(ROOT):]: o["ETag"].strip('"') for pg in s3.get_paginator("list_objects_v2").paginate(
        Bucket=BUCKET, Prefix=ROOT + "research/liquidity/") for o in pg.get("Contents", [])}

    def put_archive(item):
        key, f = item
        body = open(f, encoding="utf-8").read()
        if etags.get(key) != hashlib.md5(body.encode("utf-8")).hexdigest():
            put(key, body, "text/html; charset=utf-8", "public, max-age=60, must-revalidate", backup=key in etags)
            return key

    with cf.ThreadPoolExecutor(16) as ex:
        sent = [k for k in ex.map(put_archive, archive_files().items()) if k]
    print("archive pages new or changed:", len(sent), "of", len(archive_files()))

    # 3. the Research tab and its Archives buttons (first run only)
    research, r_type, r_cache = get("research/index.html")
    old = CHUNK_RE.search(research).group(0)
    js, j_type, j_cache = get("_next/" + old)
    new_js = patch_chunk(js)
    add_tab = "liquidity-dashboard" not in js
    if new_js == js:
        print("Research tab and Archives buttons already present in", old)
    else:
        assert not add_tab or research.count(BTN_OLD) == 1, "Research page changed: Cycle Analyzer button not found once"
        new = re.sub(r"[0-9a-f]{16}\.js$", hashlib.sha256(new_js.encode()).hexdigest()[:16] + ".js", old)
        put("_next/" + new, new_js, j_type or "application/javascript", j_cache or "public, max-age=31536000, immutable", backup=False)

        keys, tok = [], None
        while True:
            r = s3.list_objects_v2(Bucket=BUCKET, Prefix=ROOT, **({"ContinuationToken": tok} if tok else {}))
            keys += [o["Key"][len(ROOT):] for o in r.get("Contents", [])]
            if not r.get("IsTruncated"):
                break
            tok = r["NextContinuationToken"]
        pages = [k for k in keys if k.endswith((".html", ".txt")) and not k.startswith(("_next/", "polishfi/"))]

        def work(k):
            body, ctype, cache = get(k)
            if old not in body:
                return None
            out = body.replace(old, new)
            if k == "research/index.html" and add_tab:
                out = out.replace(BTN_OLD, BTN_NEW)
            put(k, out, ctype or "text/html", cache or "public, max-age=60, must-revalidate", backup=True)
            return k

        with cf.ThreadPoolExecutor(16) as ex:
            changed = [k for k in ex.map(work, sorted(pages)) if k]
        print("Research chunk", old, "->", new, "| pages repointed:", changed)

    if dry:
        print("dry run: nothing uploaded")
        return
    inv = ses.client("cloudfront").create_invalidation(DistributionId=DIST, InvalidationBatch={
        "Paths": {"Quantity": 2, "Items": ["/research/*", "/research"]}, "CallerReference": f"liquidity-{ts}-{time.time()}"})
    print("invalidation", inv["Invalidation"]["Id"], "| backups prefix", f"veerock-site/backups/{ts}-")


if __name__ == "__main__":
    main()
