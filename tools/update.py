#!/usr/bin/env python3
"""Put a file into the cricket viewer repository through the GitHub API.

    GITHUB_TOKEN=... python3 tools/update.py <local-file> <path-in-repo> "<commit message>"

Needs a fine-grained token with Contents: read and write on this repository only.
"""
import base64
import json
import os
import sys
import urllib.error
import urllib.request

REPO = "aazam-cricket/blind-cricket-live"
TOKEN = os.environ.get("GITHUB_TOKEN", "").strip()


def api(path, method="GET", body=None):
    req = urllib.request.Request(
        "https://api.github.com" + path,
        data=json.dumps(body).encode() if body else None,
        method=method,
        headers={
            "Authorization": "Bearer " + TOKEN,
            "Accept": "application/vnd.github+json",
            "User-Agent": "cricket-viewer-update",
            "X-GitHub-Api-Version": "2022-11-28",
        },
    )
    with urllib.request.urlopen(req) as r:
        return json.load(r)


def main():
    if not TOKEN:
        sys.exit("Set GITHUB_TOKEN first.")
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    local, path, message = sys.argv[1], sys.argv[2], sys.argv[3]
    body = {
        "message": message,
        "content": base64.b64encode(open(local, "rb").read()).decode(),
        "branch": "main",
    }
    try:
        body["sha"] = api("/repos/%s/contents/%s?ref=main" % (REPO, path))["sha"]
    except urllib.error.HTTPError:
        pass
    result = api("/repos/%s/contents/%s" % (REPO, path), "PUT", body)
    print(path, "->", result["commit"]["sha"][:8])


if __name__ == "__main__":
    main()
