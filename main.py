import os

LINE = (
    "Stir 1 cup flour, 1 tbsp sugar, 1 tsp baking powder, 1/2 tsp soda, "
    "3/4 cup buttermilk, 1 egg and 1 tbsp white miso in 2 tbsp warm "
    "butter; rest 10 min, fry medium-low, flip when bubbles stay open."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
