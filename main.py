import os

RECIPE = (
    "Simmer pork bones, ginger and garlic 3h, season with soy, mirin and "
    "sesame oil, boil fresh noodles 90s, top with chashu, ajitama egg and "
    "scallions, then whisk in black garlic oil."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
