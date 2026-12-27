#!/usr/bin/env python3
"""triage_sources.py - sort candidate URLs deterministically before fetching them.

Used by the research-team collectors, between WebSearch and fetch_page.py. It does
three things, all decidable from the URL alone.

1. Group by registrable domain and assign a provisional origin_cluster
   (one publisher is one origin)
2. Derive an expected source grade (grade_hint) from the domain: A for governments,
   international organisations, journals and the company's official domain; B for industry bodies, research firms and
   preprint servers; C for everything else
3. Rank by that grade and drop the second and later URL of the same cluster from the fetch
   list (a second page of one publisher adds no independent source). Every URL of the official
   domain stays: each of the company's pages states different facts

grade_hint is an expectation only. The grade that goes on an evidence unit is the
collection agent's call after reading the page, following references/roles/company-*.md. This script only decides what
to read first. The origin_cluster it assigns is provisional too; merging clusters across
fragments belongs to the orchestrator.

Examples:
    python triage_sources.py --prefix SQ1 https://www.e-stat.go.jp/x https://example.com/blog
    python triage_sources.py --prefix SQ2 --json --input candidates.txt
    python triage_sources.py --prefix SQ3 --official-domain example.co.jp https://example.co.jp/a

Exit codes: 0 = there is something to fetch / 1 = nothing to fetch (all duplicates, or no
candidates) / 2 = usage or input error
"""

import argparse
import ipaddress
import json
import re
import sys
import urllib.parse

from citation_verifier import _configure_stdout, read_text

# Multi-label public suffixes. Anything not listed falls back to the last two labels.
MULTI_SUFFIX = {
    "co.jp",
    "ne.jp",
    "or.jp",
    "go.jp",
    "ac.jp",
    "ad.jp",
    "ed.jp",
    "gr.jp",
    "lg.jp",
    "co.uk",
    "ac.uk",
    "gov.uk",
    "org.uk",
    "com.au",
    "gov.au",
    "edu.au",
    "co.kr",
    "go.kr",
    "com.cn",
    "gov.cn",
    "com.br",
    "gov.br",
    "co.in",
    "gov.in",
    "com.sg",
    "gov.sg",
    "com.hk",
    "gov.hk",
    "com.tw",
    "gov.tw",
}

# Grade A: governments, international organisations, peer-reviewed publishers, academic infrastructure
GRADE_A_SUFFIX = (
    ".go.jp",
    ".lg.jp",
    ".ac.jp",
    ".gov",
    ".mil",
    ".edu",
    ".gov.uk",
    ".int",
)
GRADE_A_DOMAIN = {
    "oecd.org",
    "worldbank.org",
    "imf.org",
    "who.int",
    "un.org",
    "europa.eu",
    "eurostat.ec.europa.eu",
    "bis.org",
    "ilo.org",
    "unesco.org",
    "iea.org",
    "doi.org",
    "ncbi.nlm.nih.gov",
    "pubmed.ncbi.nlm.nih.gov",
    "nature.com",
    "science.org",
    "sciencedirect.com",
    "springer.com",
    "link.springer.com",
    "wiley.com",
    "onlinelibrary.wiley.com",
    "tandfonline.com",
    "cell.com",
    "thelancet.com",
    "bmj.com",
    "nejm.org",
    "acm.org",
    "ieee.org",
    "jstage.jst.go.jp",
}
# Grade B: industry bodies, corporate IR, research firms, consulting firms, preprint servers
GRADE_B_SUFFIX = (".or.jp", ".gr.jp")
GRADE_B_DOMAIN = {
    "gartner.com",
    "idc.com",
    "forrester.com",
    "statista.com",
    "mckinsey.com",
    "bcg.com",
    "bain.com",
    "deloitte.com",
    "pwc.com",
    "kpmg.com",
    "ey.com",
    "accenture.com",
    "nri.com",
    "mri.co.jp",
    "jri.co.jp",
    "dir.co.jp",
    "yano.co.jp",
    "fuji-keizai.co.jp",
    "idcjapan.co.jp",
    "impress.co.jp",
    "itr.co.jp",
    "arxiv.org",
    "biorxiv.org",
    "ssrn.com",
}
# Paths on a corporate site that mark the publisher's own announcement or IR material (grade B)
GRADE_B_PATH = re.compile(
    r"/(ir|investor|investors|press|news|newsroom|release|pdf/ir)(/|$)", re.I
)

GRADE_ORDER = {"A": 0, "B": 1, "C": 2}

# Hosts where an account, named by the first path segment, is the publisher
ACCOUNT_PATH_HOSTS = {
    "github.com",
    "gitlab.com",
    "medium.com",
    "note.com",
    "qiita.com",
    "zenn.dev",
    "dev.to",
    "huggingface.co",
}
# Domains that give each account its own subdomain
ACCOUNT_SUBDOMAIN_DOMAINS = {
    "github.io",
    "substack.com",
    "blogspot.com",
    "wordpress.com",
    "hatenablog.com",
    "hatenablog.jp",
    "medium.com",
}
ARXIV_PATH_RE = re.compile(r"^/(?:abs|pdf)/([^/?#]+?)(?:v\d+)?(?:\.pdf)?/?$", re.I)


def _split(url):
    """urlsplit, with the parts of an empty URL for one that cannot be parsed."""
    try:
        parts = urllib.parse.urlsplit(url)
        if "[" in parts.netloc or "]" in parts.netloc:
            # Python before 3.11 accepts a bracketed host that is no IP address
            ipaddress.ip_address((parts.hostname or "").partition("%")[0])
        return parts
    except ValueError:
        return urllib.parse.urlsplit("")


def registrable_domain(url):
    """Return the registrable domain of a URL (www. dropped), or "" when undecidable."""
    host = (_split(url).hostname or "").lower()
    if not host:
        return ""
    host = host[4:] if host.startswith("www.") else host
    labels = host.split(".")
    if len(labels) <= 2:
        return host
    if ".".join(labels[-2:]) in MULTI_SUFFIX:
        return ".".join(labels[-3:])
    return ".".join(labels[-2:])


def origin(url):
    """Return the independence cluster of a URL: a paper by its arXiv id or DOI, a platform
    account by its account, any other page by its registrable domain."""
    parts = _split(url)
    host = (parts.hostname or "").lower()
    host = host[4:] if host.startswith("www.") else host
    domain = registrable_domain(url)
    m = ARXIV_PATH_RE.match(parts.path or "") if domain == "arxiv.org" else None
    if m:
        return "arxiv:" + m.group(1).lower()
    if domain == "doi.org" and parts.path.strip("/"):
        return "doi:" + urllib.parse.unquote(parts.path.strip("/")).lower()
    if domain in ACCOUNT_SUBDOMAIN_DOMAINS and host != domain:
        return host
    segment = (parts.path or "").strip("/").split("/")[0]
    if host in ACCOUNT_PATH_HOSTS and segment:
        return f"{host}/{segment.lower()}"
    return domain


def _is_official(url, official):
    """Tell whether the host of a URL is an official domain or a subdomain of one."""
    host = (_split(url).hostname or "").lower().removeprefix("www.")
    for value in official:
        # a caller may hand over the address of a page of the site
        value = value.strip().lower()
        domain = (
            _split(value if "//" in value else "//" + value).hostname or ""
        ).removeprefix("www.")
        if domain and (host == domain or host.endswith("." + domain)):
            return True
    return False


def grade_hint(url, official=()):
    """Return (grade, reason): the source grade expected from the URL and the official domains."""
    if _is_official(url, official):
        return "A", "the company's official domain"
    parts = _split(url)
    host = (parts.hostname or "").lower()
    domain = registrable_domain(url)
    if (
        host.endswith(GRADE_A_SUFFIX)
        or domain in GRADE_A_DOMAIN
        or host in GRADE_A_DOMAIN
    ):
        return (
            "A",
            "government, international organisation or academic-infrastructure domain",
        )
    if host.endswith(GRADE_B_SUFFIX) or domain in GRADE_B_DOMAIN:
        return "B", "industry body, research firm or consulting firm domain"
    if GRADE_B_PATH.search(parts.path or ""):
        return "B", "the publisher's own announcement or IR path"
    return "C", "none of the above (trade media, blog or secondary source)"


def triage(urls, prefix, official=()):
    """Sort the candidate URLs. Returns the result dict."""
    clusters, order = {}, []
    rows = []
    for url in dict.fromkeys(urls):  # drop repeated URLs first
        domain = registrable_domain(url)
        if not domain:
            rows.append(
                {
                    "url": url,
                    "domain": "",
                    "cluster": None,
                    "grade_hint": "C",
                    "reason": "no host in the URL",
                    "duplicate": True,
                }
            )
            continue
        key = origin(url)
        if key not in clusters:
            order.append(key)
            clusters[key] = f"{prefix}-{len(order)}"
        grade, reason = grade_hint(url, official)
        rows.append(
            {
                "url": url,
                "domain": domain,
                "cluster": clusters[key],
                "grade_hint": grade,
                "reason": reason,
                "duplicate": False,
            }
        )

    seen_clusters = set()
    # by expected grade, then by input order (read what you found first, first)
    ranked = [
        r
        for _, r in sorted(
            enumerate(rows), key=lambda p: (GRADE_ORDER[p[1]["grade_hint"]], p[0])
        )
    ]
    for r in ranked:
        # official pages neither fall under the limit of one page nor use it up
        if r["duplicate"] or _is_official(r["url"], official):
            continue
        if r["cluster"] in seen_clusters:
            r["duplicate"] = True
            r["reason"] += (
                "; an earlier URL shares this cluster (it adds no second independent source)"
            )
        else:
            seen_clusters.add(r["cluster"])

    fetch_order = [r["url"] for r in ranked if not r["duplicate"]]
    clusters = len({r["cluster"] for r in ranked if not r["duplicate"]})
    notes = []
    if fetch_order and all(
        r["grade_hint"] == "C" for r in ranked if not r["duplicate"]
    ):
        notes.append(
            "every candidate to fetch is expected to be grade C, which cannot carry a "
            "key figure; run a primary-source search first (allowed_domains)"
        )
    if clusters < 3:
        notes.append(
            f"only {clusters} independent cluster(s), short of the floor for "
            "independent sources; add a search along a different line"
        )
    return {
        "prefix": prefix,
        "candidates": len(rows),
        "clusters": clusters,
        "fetch_order": fetch_order,
        "ranked": ranked,
        "notes": notes,
    }


def main():
    _configure_stdout()
    parser = argparse.ArgumentParser(
        description="Rank candidate URLs before fetching and assign provisional origin_cluster"
    )
    parser.add_argument("urls", nargs="*", help="candidate URLs")
    parser.add_argument(
        "--prefix",
        required=True,
        help="prefix for the provisional origin_cluster (the assigned SQ, e.g. SQ1)",
    )
    parser.add_argument(
        "--input", help="file of candidate URLs, one per line (# lines ignored)"
    )
    parser.add_argument(
        "--official-domain",
        action="append",
        default=[],
        help="the company's official domain: its URLs are grade A and all are kept (repeatable)",
    )
    parser.add_argument("--json", action="store_true", help="print JSON")
    args = parser.parse_args()

    urls = list(args.urls)
    if args.input:
        try:
            urls += [
                l.strip()
                for l in read_text(args.input).split("\n")
                if l.strip() and not l.startswith("#")
            ]
        except OSError as e:
            print(f"error: cannot read the candidate file: {e}", file=sys.stderr)
            return 2
    if not urls:
        print("error: no candidate URLs", file=sys.stderr)
        return 1

    result = triage(urls, args.prefix, args.official_domain)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        for r in result["ranked"]:
            mark = "skip " if r["duplicate"] else "fetch"
            print(
                f"[{mark}] {r['grade_hint']} {r['cluster'] or '-'} {r['url']}\n"
                f"        {r['reason']}"
            )
        print(
            f"{len(result['fetch_order'])} to fetch / {result['clusters']} independent clusters"
        )
        for n in result["notes"]:
            print(f"  note: {n}")

    return 0 if result["fetch_order"] else 1


if __name__ == "__main__":
    sys.exit(main())
