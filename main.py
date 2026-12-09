import os

# Why this line works: the room is visible (a congratulation, a question about
# a due date, a stranger's belly). The regret is legible from the line itself,
# with no narration. And the broken rhythm ("...Oh. No.") sounds spoken, not written.
LINE = "Oh my god, congratulations! When are you due? ...Oh. No. You look great, though."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
