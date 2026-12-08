"""Your Houseplant's One-Line Review of You: the plant files its honest
verdict -- five stars for enthusiasm, one star for watering, and a
standing complaint about thriving on vibes alone.
"""

import os

LINE = (
    "Five stars for enthusiasm, one star for watering -- he chats with "
    "me daily, waters me never, and still expects me to thrive on vibes alone."
)


def review_the_human() -> None:
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target_dir:
        os.makedirs(target_dir, exist_ok=True)
        with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # the entry: one line, 139 characters


if __name__ == "__main__":
    review_the_human()
