import sys, os, time
sys.path.insert(0,'/home/claude/hca')
from narrate import render
from kokoro_onnx import Kokoro
while not all(os.path.exists(f'/home/claude/hca/audio/ch{n:02d}.wav') for n in range(1,13)): time.sleep(20)
k=Kokoro("/home/claude/tts/kokoro-v1.0.onnx","/home/claude/tts/voices-v1.0.bin")
for n in [int(a) for a in sys.argv[1:]]:
    src=f'/home/claude/hca/script/ch{n:02d}.txt'; out=f'/home/claude/hca/audio/ch{n:02d}.wav'
    t=time.time(); d,w=render(open(src,encoding='utf-8').read(),"bm_george",0.74,out+'.re.wav',pause_s=1.0,pause_p=1.6,k=k); os.replace(out+'.re.wav',out)
    print(f"re ch{n}: {d/60:.1f} min {time.time()-t:.0f}s",flush=True)
