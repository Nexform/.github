"""Regenerate the Products and Open source tables in profile/README.md.

Descriptions come from each repository's About field. For products, the latest
release tag is linked as well (or "Pre-release" if the repo has no release yet),
followed by the install links in PRODUCT_LINKS.
"""
import html
import json
import os
import re
import urllib.error
import urllib.request

PRODUCTS = [
    ("Clean Core Readiness", "Nexform/clean-core-readiness"),
    ("RAP Lens", "Nexform/rap-lens"),
    ("Bill of Exchange Manager", "Nexform/bill-of-exchange-manager"),
]

# Where a product is installed from, shown after its release.
PRODUCT_LINKS = {
    "Nexform/rap-lens": [
        ("Eclipse Marketplace", "https://marketplace.eclipse.org/content/rap-lens"),
        ("VS Code Marketplace", "https://marketplace.visualstudio.com/items?itemName=nexform-consulting.rap-lens"),
        ("Open VSX", "https://open-vsx.org/extension/nexform-consulting/rap-lens"),
    ],
}

OPEN_SOURCE = [
    ("ABAP Mutation Testing", "greltel/abap-mutation-testing"),
    ("ABAP Cloud Logger", "greltel/abap-cloud-logger"),
    ("ABAP Test Kit", "greltel/abap-test-kit"),
    ("ABAP Cloud Utilities", "greltel/abap-cloud-utilities"),
    ("SALVage", "greltel/salvage"),
    ("IDoctor", "greltel/IDoctor"),
    ("ABAP Point Gate", "greltel/abap-point-gate"),
    ("ABAP Form Translator", "greltel/abap-form-translator"),
    ("ABAP Dynamic Assignment", "greltel/abap-dynamic-assignment"),
]

README = "profile/README.md"


def api(path):
    """GET https://api.github.com/<path>; returns parsed JSON, or None on 404."""
    req = urllib.request.Request(
        f"https://api.github.com/{path}",
        headers={
            "Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}",
            "Accept": "application/vnd.github+json",
        },
    )
    try:
        with urllib.request.urlopen(req) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        raise


def description(full_name):
    repo = api(f"repos/{full_name}")
    if repo is None:
        raise SystemExit(f"Repository not found or not public: {full_name}")
    return (repo.get("description") or "").strip()


def release_suffix(full_name):
    """Italic release link (latest release incl. pre-releases), or 'Pre-release'."""
    releases = api(f"repos/{full_name}/releases?per_page=1") or []
    if not releases:
        return "<em>Pre-release</em>"
    rel = releases[0]
    tag = html.escape(rel["tag_name"])
    link = f'<a href="{html.escape(rel["html_url"])}">{tag}</a>'
    return f"<em>{link}{' (pre-release)' if rel.get('prerelease') else ''}</em>"


def links_suffix(full_name):
    """Italic install links of a product, or an empty string."""
    links = [
        f'<a href="{html.escape(url)}">{html.escape(label)}</a>'
        for label, url in PRODUCT_LINKS.get(full_name, [])
    ]
    return f" <em>&middot; {' &middot; '.join(links)}</em>" if links else ""


def build_table(repos, with_release=False):
    rows = [
        '<table width="100%">',
        '<tr><th width="25%">Repository</th><th>What it is</th></tr>',
    ]
    for name, full_name in repos:
        text = html.escape(description(full_name))
        if with_release:
            text = f"{text} {release_suffix(full_name)}{links_suffix(full_name)}"
        rows.append(
            f'<tr><td><a href="https://github.com/{full_name}">{html.escape(name)}</a></td>'
            f"<td>{text}</td></tr>"
        )
    rows.append("</table>")
    return "\n".join(rows)


def replace_section(text, marker, content):
    start, end = f"<!-- {marker}:START -->", f"<!-- {marker}:END -->"
    pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), re.S)
    if not pattern.search(text):
        raise SystemExit(f"Markers {start} / {end} not found in {README}")
    return pattern.sub(lambda m: f"{start}\n{content}\n{end}", text)


def main():
    with open(README, encoding="utf-8") as f:
        text = f.read()

    new = replace_section(text, "PRODUCTS", build_table(PRODUCTS, with_release=True))
    new = replace_section(new, "OSS", build_table(OPEN_SOURCE))

    if new != text:
        with open(README, "w", encoding="utf-8") as f:
            f.write(new)
        print("README updated")
    else:
        print("No changes")


if __name__ == "__main__":
    main()
