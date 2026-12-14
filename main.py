import os

LINES = [
    "TEMPLATE: Studio e-commerce photo of [PRODUCT] in",
    "[COLOR/MATERIAL], centered hero shot. Locked:",
    "lighting: soft diffused key light upper-left with gentle fill;",
    "background: seamless pure white;",
    "camera angle: straight-on eye-level;",
    "lens: 85mm, f/8, tack-sharp focus;",
    "style: clean minimalist, true color.",
    "Soft shadow beneath, square crop.",
    "No hands, text, props, or clutter.",
    "",
    "EXAMPLE: Studio e-commerce photo of a ceramic mug in",
    "speckled sage-green glaze, centered hero shot. Locked:",
    "lighting: soft diffused key light upper-left with gentle fill;",
    "background: seamless pure white;",
    "camera angle: straight-on eye-level;",
    "lens: 85mm, f/8, tack-sharp focus;",
    "style: clean minimalist, true color.",
    "Soft shadow beneath, square crop.",
    "No hands, text, props, or clutter.",
]


def main():
    text = " ".join(
        line for line in LINES[:9]
    )
    example = " ".join(
        line for line in LINES[10:]
    )
    entry = text + "\n" + example + "\n"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
