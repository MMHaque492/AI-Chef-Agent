
from chef import generate_recipe


def main():

    print("\n===== WELCOME TO AI CHEF =====")

    ingredients = input("\nEnter ingredients: ")

    cuisine = input("Enter cuisine: ")

    food_type = input("Vegetarian or Non-Vegetarian: ")

    print("\n👨‍🍳 AI Chef is preparing your recipe...\n")

    try:
        recipe = generate_recipe(
            ingredients,
            cuisine,
            food_type
        )

        print("\n===== YOUR RECIPE =====\n")
        print(recipe)

    except Exception as e:
        print("Error:", e)


if __name__ == "__main__":
    main()
