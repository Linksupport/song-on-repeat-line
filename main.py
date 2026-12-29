import os

TEXT = ("Ten million fireflies lit up the world as I fell asleep - Owl City, Fireflies; "
        "the synth sparkles like the word \"fireflies\" and I hit replay for that first "
        "breath of the verse.")

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
