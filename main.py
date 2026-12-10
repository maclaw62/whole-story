"""One-line entry for make.fun — a whole tiny story in a single line."""

import os

ENTRY = "Old Mrs. Chen kept the bakery's last loaf for the boy who never came, until one rainy Tuesday he did — grey-haired, holding her grandson's hand — and she finally learned his name was the same as the son she'd lost."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    print(ENTRY)

if __name__ == "__main__":
    main()
