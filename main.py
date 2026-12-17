import os

ENTRY = """Libre-inspired kitchen perfume (original blend, one 20g bottle)
Top: lavender oil 1.00g, mandarin oil 0.60g, petitgrain oil 0.40g, blackcurrant absolute 0.30g
Heart: orange blossom absolute 0.60g, jasmine absolute 0.40g (lavender carries through)
Base: vanilla absolute 0.30g, cedarwood oil 0.20g, white musk fragrance oil 0.15g, synthetic ambergris (ambroxan) 0.05g
Perfumer's alcohol 16.00g
Mix: Warm thick absolutes in your hands. Weigh base, heart, then top into a clean glass spray bottle on a 0.01g scale. Add alcohol, cap, shake 30 seconds. Macerate in a dark cupboard 14 days, shaking daily; rest 2 days, then spray. If sharp, rest another week.
Patch test: Dab a little inside your elbow, wait 24 hours, and do not use it if redness or itching appears.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.replace(tmp_path, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
