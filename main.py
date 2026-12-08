import os

ENTRY = """MILO ANIMATION FORMULA

LOCK (use in every prompt): Milo, orange tabby, cream belly, green eyes, pink nose, red scarf; paper rain lantern, amber glow, bamboo handle. Look: soft 3D, teal-blue rainy palette, amber light, wet streets. Sound: rain -18dB, paws, lantern hum, silent until glow.

PROMPT TEMPLATE: "[LOCK] Scene: [SCENE]. Camera: [SHOT]. Action: [ACTION]. Mood: [MOOD]. Style: soft 3D, 16:9, seed 42, same Milo and lantern."

WORKFLOW: 1) 8-scene beat sheet. 2) Keyframes, seed 42, 16:9, 24fps. 3) Animate in Runway/Kling, 4s clips, motion 5/10. 4) Upscale Topaz 2x. 5) DaVinci edit: cut on glow, teal/amber grade. 6) Mix: rain -18dB, chime on glow.

SCENES: 1) Rainy street: Milo walks, head low, lantern dark. 2) Alley: Milo finds lantern, nose touches it, a flicker. 3) Glow: lantern lights, rain turns gold, Milo smiles, camera pulls back.

GATE: Before final render, check Milo's scarf, eyes and lantern in all 8 frames side by side; fix drift, re-render that scene only."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(f"Wrote /output/entry.txt ({len(ENTRY)} characters)")
