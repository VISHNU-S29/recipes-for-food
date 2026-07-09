# Food Recipe Identifier

recipes = {
    "biryani": {
        "ingredients": [
            "2 cups basmati rice", "500g chicken", "2 onions",
            "2 tomatoes", "Biryani masala", "Curd", "Oil", "Salt"
        ],
        "steps": [
            "Marinate the chicken with curd and spices.",
            "Cook rice until 70% done.",
            "Cook chicken with onions and tomatoes.",
            "Layer rice over chicken.",
            "Cook on low heat for 20 minutes.",
            "Serve hot."
        ]
    },

    "veg rice": {
        "ingredients": [
            "2 cups cooked rice", "Carrot", "Beans", "Peas",
            "Onion", "Soy sauce", "Oil", "Salt"
        ],
        "steps": [
            "Heat oil.",
            "Fry onions and vegetables.",
            "Add cooked rice.",
            "Add soy sauce and salt.",
            "Mix well and serve."
        ]
    },

    "chicken rice": {
        "ingredients": [
            "2 cups cooked rice", "300g chicken", "Onion",
            "Pepper", "Salt", "Oil"
        ],
        "steps": [
            "Cook chicken with spices.",
            "Fry onions.",
            "Add chicken and rice.",
            "Mix well.",
            "Serve hot."
        ]
    },

    "noodles": {
        "ingredients": [
            "Noodles", "Carrot", "Capsicum",
            "Cabbage", "Soy sauce", "Oil", "Salt"
        ],
        "steps": [
            "Boil noodles.",
            "Fry vegetables.",
            "Add noodles.",
            "Add soy sauce.",
            "Mix and serve."
        ]
    },

    "fried rice": {
        "ingredients": [
            "Cooked rice", "Vegetables",
            "Soy sauce", "Pepper", "Oil"
        ],
        "steps": [
            "Heat oil.",
            "Cook vegetables.",
            "Add rice.",
            "Add soy sauce.",
            "Mix well."
        ]
    },

    "idli": {
        "ingredients": [
            "Idli batter", "Oil"
        ],
        "steps": [
            "Grease idli plates.",
            "Pour batter.",
            "Steam for 10 minutes.",
            "Serve with chutney."
        ]
    },

    "dosa": {
        "ingredients": [
            "Dosa batter", "Oil"
        ],
        "steps": [
            "Heat tawa.",
            "Spread batter.",
            "Add oil.",
            "Cook until crispy.",
            "Serve hot."
        ]
    },

    "chapati": {
        "ingredients": [
            "Wheat flour", "Water", "Salt"
        ],
        "steps": [
            "Prepare dough.",
            "Roll chapati.",
            "Cook on tawa.",
            "Serve hot."
        ]
    },

    "paneer butter masala": {
        "ingredients": [
            "Paneer", "Butter", "Tomato puree",
            "Cream", "Onion", "Spices"
        ],
        "steps": [
            "Cook onion and tomato.",
            "Add spices.",
            "Add paneer.",
            "Add cream.",
            "Serve hot."
        ]
    },

    "chicken curry": {
        "ingredients": [
            "Chicken", "Onion", "Tomato",
            "Spices", "Oil"
        ],
        "steps": [
            "Fry onions.",
            "Add tomatoes.",
            "Add spices.",
            "Cook chicken.",
            "Serve."
        ]
    },

    "egg fried rice": {
        "ingredients": [
            "Cooked rice", "Eggs",
            "Soy sauce", "Pepper", "Oil"
        ],
        "steps": [
            "Scramble eggs.",
            "Add rice.",
            "Add soy sauce.",
            "Mix well.",
            "Serve."
        ]
    },

    "pasta": {
        "ingredients": [
            "Pasta", "Tomato sauce",
            "Garlic", "Cheese"
        ],
        "steps": [
            "Boil pasta.",
            "Prepare sauce.",
            "Mix pasta with sauce.",
            "Add cheese.",
            "Serve."
        ]
    },

    "burger": {
        "ingredients": [
            "Burger buns", "Patty",
            "Cheese", "Tomato",
            "Lettuce", "Mayonnaise"
        ],
        "steps": [
            "Toast buns.",
            "Cook patty.",
            "Add vegetables and cheese.",
            "Assemble burger.",
            "Serve."
        ]
    }
}

print("=" * 40)
print("      FOOD RECIPE IDENTIFIER")
print("=" * 40)

print("\nAvailable Foods:")
for food in recipes:
    print("-", food.title())

while True:
    food_name = input("\nEnter food name (or 'exit' to quit): ").lower()

    if food_name == "exit":
        print("Thank you for using Food Recipe Identifier!")
        break

    elif food_name in recipes:
        print("\n" + "=" * 40)
        print("Recipe for:", food_name.title())
        print("=" * 40)

        print("\nIngredients:")
        for ingredient in recipes[food_name]["ingredients"]:
            print("•", ingredient)

        print("\nCooking Steps:")
        for i, step in enumerate(recipes[food_name]["steps"], start=1):
            print(f"{i}. {step}")

    else:
        print("\nRecipe not found!")
        print("Please choose one of the available foods.")