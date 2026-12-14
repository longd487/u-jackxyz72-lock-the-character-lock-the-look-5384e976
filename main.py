import os

TEXT = """MISO(original):teal bob,amber eyes,left crescent earring,mustard hoodie,navy shorts,4-head chibi,flat cel,ink outline.
1 SHEET:front/3-4/side/back,6 expr,4 poses,hex palette,outfit/prop close-ups,plain bg.3 hero refs,reuse always.
2 LOCK:line1 verbatim;same seed;char-ref .75-.85,style .5;LoRA/adapter 15-25 crops,'miso-chan' if avail.State wardrobe/prop/bg;1 change/retake.
3 SHOT:[lock][action/expr][wardrobe/prop][set][camera size/lens/angle/move][light/time][style] Neg:new face/hair/outfit,extra fingers,morph,text,flicker.4-6s;cut on action,match eyeline/direction,seed=last frame.
4 VOICE:profile(age/pitch/pace/accent)+30s clone,1 session,-16LUFS;<=12 words/shot,.3s handles,lip-sync final audio/visemes.Ambience/set;music-12dB under speech;SFX on contact.
5 FINISH:720p>face-match@100%>deflicker/temporal>inpaint hands/eyes>24/30fps interp>2x upscale last;H.264 CRF16-18/AAC192k/sRGB+captions.
FIX drift:raise ref/shorten;outfit:restate;voice:same clone;flicker:lower motion/CFG."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
