"""ACE-Step 1.5 CPU test (DiT only, no LM) for Warm Mug Radio. Test branch only, never used by live jobs.

Usage: python gen.py <ace_repo_dir> <out_dir>
Makes a few instrumental lofi tracks and writes timings to <out_dir>/report.json.
"""
import json, os, sys, time

ace, out = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
os.makedirs(out, exist_ok=True)
sys.path.insert(0, ace)
os.chdir(ace)

from acestep.handler import AceStepHandler
from acestep.inference import GenerationParams, GenerationConfig, generate_music

DUR = int(os.environ.get("TRACK_SECONDS", "150"))
PROMPTS = [
    ("Amber Lamp", "Warm lofi hip hop instrumental, dusty vinyl crackle, soft Rhodes piano chords, mellow boom bap drums, warm upright bass, rainy evening, cozy and calm, no vocals", 78, "D minor"),
    ("Window Snow", "Chill lofi jazz instrumental, brushed drums, muted trumpet, gentle nylon guitar, soft tape hiss, snowy night by the window, relaxing study music, no vocals", 72, "F major"),
    ("Slow Kettle", "Calm ambient lofi instrumental, soft felt piano, warm pads, light lazy beat, subtle birdsong texture, quiet morning coffee, peaceful, no vocals", 70, "C major"),
]

rep = {"duration_target": DUR, "tracks": []}
t0 = time.time()
h = AceStepHandler()
msg, ok = h.initialize_service(project_root=ace, config_path="acestep-v15-turbo", device="cpu",
                               offload_to_cpu=False, use_mlx_dit=False)
rep["init_seconds"] = round(time.time() - t0, 1)
rep["init_msg"] = str(msg)[:500]
print("init", ok, msg, flush=True)
if not ok:
    json.dump(rep, open(f"{out}/report.json", "w"), indent=1)
    sys.exit(1)

for name, cap, bpm, key in PROMPTS:
    p = GenerationParams(task_type="text2music", thinking=False, caption=cap, lyrics="[Instrumental]",
                         instrumental=True, bpm=bpm, keyscale=key, timesignature="4", vocal_language="en",
                         duration=DUR, inference_steps=8, guidance_scale=1.0, seed=-1)
    c = GenerationConfig(batch_size=1, audio_format="wav")
    t = time.time()
    r = generate_music(h, None, params=p, config=c, save_dir=out)
    el = round(time.time() - t, 1)
    paths = [a.get("path") for a in (r.audios or [])]
    rep["tracks"].append({"name": name, "ok": bool(r.success), "seconds": el, "paths": paths,
                          "status": str(r.status_message)[:300]})
    print(name, r.success, el, paths, flush=True)
    json.dump(rep, open(f"{out}/report.json", "w"), indent=1)
