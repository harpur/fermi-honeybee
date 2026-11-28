"""Build the site from content.md.

    python scripts/build.py            # writes _site/index.html and _site/fermi-honeybee-cheatsheet.pdf
    python scripts/build.py --no-pdf   # HTML only (no Playwright needed)

Needs pandoc (3.x) on the PATH; the PDF also needs `pip install playwright` and
`playwright install chromium`, plus the Roboto font so the PDF matches the web page.
Set CHROMIUM_PATH to use an existing Chrome/Chromium instead of Playwright's download.

The GitHub links and the "Cite as" line are filled in automatically: on GitHub Actions from
GITHUB_REPOSITORY, locally from the `origin` git remote. Set SITE_REPO=owner/name to override.
"""
import datetime
import os
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "_site"
PDF_NAME = "fermi-honeybee-cheatsheet.pdf"
TITLE = "Honey Bee Fermi Math Cheatsheet"
STATIC = ["favicon.svg"]  # copied as-is into _site

FOOTER = (
    '<div style="font-family:Roboto,sans-serif;font-size:7.5pt;color:#5a4c33;width:100%;'
    'padding:0 12mm;display:flex;justify-content:space-between;">'
    f"<span>{TITLE}</span><span>{{url}}</span>"
    '<span>Page <span class="pageNumber"></span> of <span class="totalPages"></span></span></div>'
)


def repo_slug():
    """owner/name of the GitHub repo, or a placeholder."""
    slug = os.environ.get("SITE_REPO") or os.environ.get("GITHUB_REPOSITORY")
    if not slug:
        try:
            url = subprocess.run(["git", "remote", "get-url", "origin"], cwd=ROOT,
                                 capture_output=True, text=True, check=True).stdout.strip()
            m = re.search(r"github\.com[:/]([^/]+/[^/]+?)(\.git)?$", url)
            slug = m.group(1) if m else None
        except (subprocess.CalledProcessError, FileNotFoundError):
            slug = None
    return slug or "YOUR-USERNAME/fermi-honeybee"


def site_urls():
    slug = repo_slug()
    owner, name = slug.split("/", 1)
    if name.lower() == f"{owner.lower()}.github.io":   # user site served at the root
        pages = f"https://{owner.lower()}.github.io/"
    else:
        pages = f"https://{owner.lower()}.github.io/{name}/"
    return {"repo_url": f"https://github.com/{slug}", "pages_url": pages, "owner": owner}


def build_html(urls):
    SITE.mkdir(exist_ok=True)
    (SITE / ".nojekyll").touch()
    for f in STATIC:
        shutil.copy(ROOT / f, SITE / f)
    out = SITE / "index.html"
    meta = {**urls, "pdf_name": PDF_NAME, "year": str(datetime.date.today().year),
            "build_date": datetime.date.today().isoformat()}
    cmd = [
        "pandoc", "content.md",
        "--from", "markdown",
        "--to", "html5",
        "--standalone",
        "--template", "template.html",
        "--citeproc",
        "--mathml",
        "--columns", "10000",  # keep pipe-table widths under CSS control
        "--output", str(out),
    ]
    for k, v in meta.items():
        cmd += ["--metadata", f"{k}={v}"]
    subprocess.run(cmd, cwd=ROOT, check=True)
    print("wrote", out, "for", urls["repo_url"])
    return out


def build_pdf(html, urls):
    from playwright.sync_api import sync_playwright

    out = SITE / PDF_NAME
    with sync_playwright() as p:
        exe = os.environ.get("CHROMIUM_PATH")
        browser = p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()
        # viewport = US Letter width minus 12 mm side margins, so text wraps as on paper
        page = browser.new_page(viewport={"width": 725, "height": 956})
        page.emulate_media(media="print")
        page.goto(html.as_uri())
        page.wait_for_timeout(500)
        page.evaluate("document.body.classList.add('pdf')")
        sizes = page.evaluate("window.fitAll()")
        print("PDF page font sizes (pt):", [round(x, 2) for x in sizes])
        for i, s in enumerate(sizes, 1):
            if s < 7:
                print(f"warning: page {i} is getting crowded (font {s:.1f} pt); consider trimming it")
        url = urls["pages_url"].replace("https://", "")
        page.pdf(
            path=str(out),
            format="Letter",
            print_background=True,
            prefer_css_page_size=True,
            display_header_footer=True,
            header_template="<div></div>",
            footer_template=FOOTER.replace("{url}", url),
        )
        browser.close()
    print("wrote", out)


if __name__ == "__main__":
    urls = site_urls()
    html = build_html(urls)
    if "--no-pdf" not in sys.argv:
        build_pdf(html, urls)
