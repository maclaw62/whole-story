"""One line, one whole story: a lighthouse keeper, thirty years of waiting, and a light that answers back.
"""

import os

LINE = (
    "Mara kept the lighthouse lit for thirty years, though no ship had "
    "come since the war; tonight a small light answered from the sea, and "
    "for the first time, she was the one being guided home."
)


def whole_story() -> None:
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target_dir:
        os.makedirs(target_dir, exist_ok=True)
        with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # entry verified: one line, 189 characters, a whole tiny story


if __name__ == "__main__":
    whole_story()
