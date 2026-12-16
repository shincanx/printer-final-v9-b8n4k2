import os

TEXT = "Your job isn't stuck in my queue — it's behind the 12-page final_FINAL_v9 you swore was the last one."


def main():
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
