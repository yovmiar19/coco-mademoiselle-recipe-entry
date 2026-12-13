import os

ENTRY = """Paris Morning, inspired-by — one 10 ml spray, kitchen gear only: small glass, pipette, dark spray bottle. Layer it like dressing: base first, citrus last — opens bright, settles soft.
Oils from any aromatherapy shop: Sicilian orange, bergamot, rose, jasmine, patchouli, vetiver, vanilla. Lychee as lychee flavour oil; white musk as musk fragrance oil. Plus perfumer's alcohol.
1) Count 40 drops concentrate (2 ml) in layer order: base patchouli 6, vetiver 2, vanilla 4, white musk 2; heart May rose 6, jasmine 4, lychee 2; top Sicilian orange 8, bergamot 6.
2) Swirl between layers. 3) Add 8 ml alcohol (2+8=10 ml, 20%), cap, shake.
4) Rest 5 days in a drawer, shake daily. Patch-test, spray twice on wrists: orange sparkles, rose-jasmine follows, patchouli-vanilla lingers. Keep from heat."""

assert 6 + 2 + 4 + 2 + 6 + 4 + 2 + 8 + 6 == 40  # drops = 2 ml concentrate
assert 1 <= len(ENTRY) <= 800  # gate
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
