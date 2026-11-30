"""Regenerate the Open source table in profile/README.md from each repo's About description."""
import json
import os
import re
import urllib.request

REPOS = [
    ("ABAP Cloud Logger", "greltel/abap-cloud-logger"),
    ("ABAP Test Kit", "greltel/abap-test-kit"),
    ("ABAP Cloud Utilities", "greltel/abap-cloud-utilities"),
    ("SALVage", "greltel/salvage"),
    ("IDoctor", "greltel/IDoctor"),
    ("ABAP Point Gate", "greltel/abap-point-gate"),
    ("ABAP Form Translator", "greltel/abap-form-translator"),
    ("ABAP Dynamic Assignment", "greltel/abap-dynamic-assignment"),
]

START, END = "<!-- OSS:START -->", "<!-- OSS:END -->"
README = "profile/README.md"


def description(full_name):
    req = urllib.request.Request(
        f"https://api.github.com/repos/{full_name}",
        headers={
            "Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}",
            "Accept": "application/vnd.github+json",
        },
    )
    with urllib.request.urlopen(req) as r:
        desc = json.load(r).get("description") or ""
    return desc.replace("|", "\\|").strip()


def main():
    rows = ["| Repository | What it is |", "|---|---|"]
    for name, full_name in REPOS:
        rows.append(f"| [{name}](https://github.com/{full_name}) | {description(full_name)} |")
    table = "\n".join(rows)

    with open(README, encoding="utf-8") as f:
        text = f.read()

    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
    if not pattern.search(text):
        raise SystemExit(f"Markers {START} / {END} not found in {README}")

    new = pattern.sub(lambda m: f"{START}\n{table}\n{END}", text)
    if new != text:
        with open(README, "w", encoding="utf-8") as f:
            f.write(new)
        print("README updated")
    else:
        print("No changes")


if __name__ == "__main__":
    main()
