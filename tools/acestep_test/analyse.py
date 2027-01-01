"""Objective checks for the ACE-Step test tracks vs one current vidIQ track. Writes mp3 + spectrogram + stats."""
import glob, json, os, subprocess, sys
import numpy as np, librosa

src, dst = sys.argv[1], sys.argv[2]
os.makedirs(dst, exist_ok=True)
stats = {}
for i, f in enumerate(sorted(glob.glob(f"{src}/**/*.wav", recursive=True))):
    tag = "ref_vidiq" if "/ref/" in f else f"ace_{i}"
    ln = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", f, "-af", "loudnorm=print_format=json", "-f", "null", "-"],
                        capture_output=True, text=True).stderr
    ln = json.loads(ln[ln.rindex("{"):ln.rindex("}") + 1])
    sil = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", f, "-af", "silencedetect=n=-45dB:d=1.5", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    sil = [l.split("silence_")[1].strip() for l in sil.splitlines() if "silence_start" in l or "silence_end" in l]
    y, sr = librosa.load(f, sr=22050, mono=True)
    tempo, beats = librosa.beat.beat_track(y=y, sr=sr)
    bt = np.diff(librosa.frames_to_time(beats, sr=sr))
    rms = librosa.feature.rms(y=y)[0]
    seg = np.array_split(rms, 10)
    flat = float(np.mean(librosa.feature.spectral_flatness(y=y)))
    cent = float(np.mean(librosa.feature.spectral_centroid(y=y, sr=sr)))
    clip = float(np.mean(np.abs(y) > 0.99))
    stats[tag] = {"file": os.path.basename(f), "seconds": round(len(y) / sr, 1),
                  "lufs": ln["input_i"], "true_peak": ln["input_tp"], "lra": ln["input_lra"],
                  "tempo": float(np.atleast_1d(tempo)[0]), "beat_interval_cv": round(float(np.std(bt) / np.mean(bt)), 3) if len(bt) > 2 else None,
                  "rms_by_tenth": [round(float(np.mean(s)), 4) for s in seg], "flatness": round(flat, 4),
                  "centroid_hz": round(cent), "clipped_fraction": clip, "silences": sil}
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", f, "-lavfi", "showspectrumpic=s=1000x300:legend=0", f"{dst}/{tag}_spec.png"])
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", f, "-t", "150", "-b:a", "128k", f"{dst}/{tag}.mp3"])
json.dump(stats, open(f"{dst}/stats.json", "w"), indent=1)
print(json.dumps(stats, indent=1))
