"""Checks whether Instagram takes a reel file, WITHOUT publishing it: the upload is processed and then left to expire.
  python3 tools/ig_reel_test.py posted/<name>.mp4      (runs in ig-diagnose.yml, input reel; uses the Cricket Ki Baat account)"""
import os
import pathlib
import sys

import requests

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import igpost  # noqa: E402

page, token = os.environ["FB_PAGE_ID"], os.environ["FB_PAGE_TOKEN"]
igpost._publish = lambda *a, **k: "READY (not published)"   # nothing goes public
print(igpost.post_ig_reel(page, token, pathlib.Path(sys.argv[1]), "test"))   # the real posting code, retries included
