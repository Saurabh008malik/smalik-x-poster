"""Finished Facebook/Instagram versions of the creative Shorts (28 Dec 2026).

  python story/creative.py <folder with the YouTube files> <out folder> [id ...]
Ends each video before "just above this title" (cuts.json) and adds the page end card. Push the results on
story-media-creative-<n> branches (list them in src/creative_media.json), then run build_queue.py. They have branches of
their own because the feed-shorts-creative-* branches of the YouTube uploader are reused for newer Shorts.
"""
import pathlib
import sys

import endcard
from build_queue import CHAN, MORE, table
from common import HERE, load


def main():
    src, out, want = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]), sys.argv[3:]
    out.mkdir(exist_ok=True)
    cuts, shorts = load("src/cuts.json"), {s["id"]: s for s in load(str(HERE.parent / "ytq/shorts.json"))}
    for fid, *_, soon in table("creative"):
        if want and fid not in want:
            continue
        c = CHAN[fid.split("-")[0]]
        endcard.make(src / f"{fid}.mp4", cuts[f"{fid}.mp4"], out / f"{fid}.mp4", c["handle"], shorts[fid]["long_title"].split("|")[0].strip(),
                     c["outro"], line=MORE[fid]["line"] if fid in MORE else f"comes to YouTube on {soon}" if soon else "is on YouTube", hq=True,
                     head=MORE.get(fid, {}).get("head", "The full story"))
        print(fid, flush=True)


if __name__ == "__main__":
    main()
