# Blind cricket tournament — public viewer page

One public link, no app and no login: https://aazam-cricket.github.io/blind-cricket-live/

Built for Mo Aazam's blind cricket tournament. The people who open it are mostly blind and use a
screen reader, so the page is semantic HTML with real headings, lists and links, no images of text,
and nothing carried by colour alone. It reads well with TalkBack in Chrome on Android.

## What is on the page

- **Live score** — the newest message from the scorer's feed, or "no match is live right now".
- **Teams** — every team; open one for every player with their name, B1/B2/B3 and the captain.
- **Matches** — every match; open one for both playing elevens, the score and the result.
- **Schedule** — which match is when, grouped by day.

## Files

- `index.html` — the whole page (one file, no dependencies, no build step).
- `data/snapshot.json` — the tournament data the page shows. This is the file to update.
- `data/sample.json` — sample data for checking the page; open with `?data=data/sample.json`
  and it says on screen that it is sample data, not the real tournament.

## Data shape (`data/snapshot.json`)

```json
{
  "format": "acs-viewer-1",
  "tournament": {
    "name": "26वां डॉ. शकुंतला मिश्रा इंटर स्टेट विजुअली इम्पेयर्ड क्रिकेट टूर्नामेंट",
    "nameEn": "26th Dr. Shakuntala Misra Inter State Visually Impaired Cricket Tournament",
    "organiser": "डॉ. शकुंतला मिश्रा स्मृति सेवा संस्थान",
    "organiserEn": "Dr. Shakuntala Misra Smriti Seva Sansthan",
    "dates": "16 से 20 दिसंबर 2026",
    "datesEn": "16 to 20 December 2026",
    "venue": "टी. एस. मिश्रा मेडिकल कॉलेज ग्राउंड, लखनऊ, अमौसी के पास",
    "venueEn": "T. S. Misra Medical College Ground, Lucknow, near Amausi"
  },
  "updated": "2026-12-16T09:30:00+05:30",
  "feed": { "liveUrl": "", "snapshotUrl": "" },
  "teams": [
    { "id": "up", "name": "Uttar Pradesh",
      "players": [ { "id": "up1", "name": "Mohammad Azam", "category": "B1", "captain": true } ] }
  ],
  "matches": [
    { "id": "m1", "number": 1, "teamAId": "up", "teamBId": "bihar",
      "start": "2026-12-16T10:00:00+05:30", "venue": "…",
      "status": "scheduled | live | finished",
      "scoreA": "186/4 (20)", "scoreB": "154/9 (20)",
      "result": "Uttar Pradesh won by 32 runs",
      "xiA": ["up1"], "xiB": ["bihar1"] }
  ]
}
```

Every tournament field has a Hindi form and an English form (`name` / `nameEn`); the page shows the
Hindi one when the reader is in Hindi and the English one otherwise. A match may carry its own
`venue`; when it does not, the tournament's `venue` is used, because the tournament has two grounds.

`feed.liveUrl` is any HTTPS URL that returns the newest live score. The page accepts three shapes:
one JSON object, a JSON array, or newline-delimited JSON (what the free service returns). A live
object looks like:

```json
{ "format": "acs-live-1", "matchId": "m1", "teamA": "Delhi", "teamB": "Maharashtra",
  "scoreA": "92/3", "oversA": "11.4", "scoreB": "", "oversB": "",
  "status": "live", "note": "Rohit Verma 38 not out", "result": "", "time": 1797347400 }
```

Plain text also works: whatever text the feed returns is shown verbatim as the live score.

`feed.snapshotUrl` is optional. If the app publishes the whole tournament JSON as numbered parts
(`ACSV1 <part>/<total> <fragment>`), or as one JSON object, the page uses that instead of
`data/snapshot.json`.

**The page never carries a scorer code or a topic name.** The feed URL lives in this data file, so a
code never appears in the page source. Keep it that way: anything in this repository is public.

## Updating the page

Either sign in to github.com as `aazam-cricket` and edit `data/snapshot.json` in the browser, or:

```bash
GITHUB_TOKEN=<fine-grained token, Contents: read and write on this repo> \
  python3 tools/update.py data/snapshot.json data/snapshot.json "Update tournament data"
```

A fine-grained token scoped to this repository only, with Contents read and write, is enough.
GitHub Pages rebuilds about a minute after a commit.

## Hosting

GitHub Pages, free, on a public repository, from the `main` branch, root folder. No build step, no
credits, no trial. Soft limits: 1 GB site size and about 100 GB a month of traffic.
