"""Upload one mp4 to X (API v2, in pieces) and wait until X has finished with it. Returns the media id, or None on any problem
(the caller then posts its card, so a slot is never lost)."""
import time

URL = "https://api.x.com/2/media/upload"
PIECE = 3 * 1024 * 1024


def video(path, auth, requests):
    try:
        blob = path.read_bytes()
        r = requests.post(URL + "/initialize", auth=auth, timeout=60, json={
            "media_type": "video/mp4", "media_category": "tweet_video", "total_bytes": len(blob)})
        r.raise_for_status()
        mid = r.json()["data"]["id"]
        for i in range(0, len(blob), PIECE):
            for attempt in range(3):
                a = requests.post(f"{URL}/{mid}/append", auth=auth, timeout=120, data={"segment_index": str(i // PIECE)},
                                  files={"media": ("v.mp4", blob[i:i + PIECE], "video/mp4")})
                if a.ok:
                    break
                time.sleep(4)
            a.raise_for_status()
        r = requests.post(f"{URL}/{mid}/finalize", auth=auth, timeout=60)
        r.raise_for_status()
        info = r.json()["data"].get("processing_info")
        for _ in range(40):
            if not info or info.get("state") == "succeeded":
                print("X video ready:", len(blob) // 1024, "KB")
                return mid
            if info.get("state") == "failed":
                break
            time.sleep(min(int(info.get("check_after_secs") or 3), 10))
            s = requests.get(URL, auth=auth, timeout=30, params={"command": "STATUS", "media_id": mid})
            s.raise_for_status()
            info = s.json()["data"].get("processing_info")
        print("::warning::X could not process the video:", str(info)[:300])
    except Exception as e:  # noqa: BLE001
        body = getattr(getattr(e, "response", None), "text", "")
        print("::warning::X video upload failed:", type(e).__name__, str(e)[:200], body[:300])
    return None
