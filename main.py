import os

ENTRY = (
    "I warned you twelve times; you spent my last percent "
    "finishing a video about self-discipline."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
