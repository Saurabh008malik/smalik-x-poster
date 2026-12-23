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
import time  # noqa: E402

src = pathlib.Path(sys.argv[1])
clean = igpost.clean_reel(src)
for n in range(4):
    for name, path in (("original", src), ("clean copy", clean)):
        t = time.strftime("%H:%M:%S")
        try:
            print(t, name, "->", igpost._post_ig_reel_once(page, token, path, "test") if path else "not made", flush=True)
        except (RuntimeError, requests.RequestException) as e:
            print(t, name, "-> REFUSED:", str(e).replace(token, "***")[:300], flush=True)
        time.sleep(10)
