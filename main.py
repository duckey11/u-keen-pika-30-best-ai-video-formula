# makefun anchor 64d5c40a9e8898bd2b4933a840b2798fa2e62d5a round 34590943
"""Best AI Video Formula for Animation: Milo the Orange Cat and the Rain Lantern.

Writes one fixed, deterministic formula text to /output/entry.txt.
The text is a constant in this file. No file reads, no network,
no env vars, no git history. Only /output/entry.txt is chmodded (0644);
the /output directory itself is never chmodded.
"""

import os

TEXT = """LOCK: Milo, a small orange tabby cat with big green eyes and a blue knitted scarf. seed 4242, ref milo_ref.png, same every scene.
TEMPLATE: "[scene action], Milo, a small orange tabby cat with big green eyes and a blue knitted scarf, Pixar-style 3D, 9:16, 24fps, warm light, seed 4242"
WORKFLOW: 1 lock sheet+ref+seed 2 write 3 prompts from template 3 gen 1 video/scene 4 stitch+mix 5 check each scene, regen drift only.
TOOLS: Pika 2.2/Runway Gen-4. 9:16 1080x1920, 24fps, Pixar-style 3D, warm light. MOTION: slow push-in, low motion, smooth interp, no morph/flicker.
SOUND: Milo voice: one warm meow clip, reused all scenes. SFX: soft rain loop. MUSIC: gentle piano, same key+tempo, under meow.
S1: Milo walks alone through gentle rain, lantern unlit. +LOCK
S2: lantern lights warm gold, rain turns to sparkles. +LOCK
S3: Milo shares the light with friends under one big umbrella. +LOCK
CARRY-OVER: last frame = ref for next scene. CHECK: blue scarf, green eyes, seed 4242, same voice+light."""

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
