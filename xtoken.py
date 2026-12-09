"""X login for @Smalik_wc posts (poster.py, report.py).

If xacc/tokens/smk.enc exists (made by the "X accounts - connect" workflow, account = smk),
it is used; otherwise the X_ACCESS_TOKEN / X_ACCESS_TOKEN_SECRET secrets are used.
The file is encrypted with the app secret, so it is useless without the repo secrets.
"""
import base64
import hashlib
import json
import os
import pathlib

from requests_oauthlib import OAuth1

TOKEN = pathlib.Path(__file__).parent / "xacc" / "tokens" / "smk.enc"


def user_auth():
    ck, cs = os.environ["X_CONSUMER_KEY"], os.environ["X_CONSUMER_SECRET"]
    if TOKEN.exists():
        try:
            from cryptography.fernet import Fernet
            key = base64.urlsafe_b64encode(hashlib.sha256((cs + ":xacc:smk").encode()).digest())
            t = json.loads(Fernet(key).decrypt(TOKEN.read_bytes()))
            return OAuth1(ck, cs, t["token"], t["secret"])
        except Exception as e:  # wrong app secret / missing package -> fall back to the old secrets
            print("smk token not usable, using X_ACCESS_TOKEN secret:", type(e).__name__)
    return OAuth1(ck, cs, os.environ["X_ACCESS_TOKEN"], os.environ["X_ACCESS_TOKEN_SECRET"])
