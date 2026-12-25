import os

TEXT = """PlainSight Alt Text, which sells: Alt text for product photos, written from the photo itself.
The job: From these notes alone, write alt text under 150 characters each: 1) blue linen shirt, folded, white background. 2) brass desk lamp, lit, beside a notebook. Name only what is noted; return a numbered list.
The work: 1. Folded blue linen shirt on a white background. / 2. Lit brass desk lamp beside a notebook.
The Shift Lead, 74 out of 100: Both lines are right and short. Say in one line that the photo itself was not given, so the notes were the only source.
The work again: 1. Folded blue linen shirt on a white background. / 2. Lit brass desk lamp beside a notebook. / Note: The photos themselves were not given; these use the notes alone.
The Shift Lead, 92 out of 100, good work: The notes are the only source and you said so. Both lines are short and only name what was noted. You start now."""

assert 1 <= len(TEXT) <= 1000
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
