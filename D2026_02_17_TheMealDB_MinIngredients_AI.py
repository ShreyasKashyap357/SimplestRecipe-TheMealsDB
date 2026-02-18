import requests
import string

def find_meal_with_least_ingredients():
    base_url = "https://www.themealdb.com/api/json/v1/1/search.php?f="
    min_ingredients = float('inf')
    least_ingredient_meal = None

    print("Scanning database for the meal with the least ingredients...")

    # Iterate through every letter of the alphabet
    for letter in string.ascii_lowercase:
        response = requests.get(base_url + letter)
        data = response.json()

        # Check if the API returned any meals for this letter
        if data.get('meals'):
            for meal in data['meals']:
                # Count non-empty ingredient fields
                ingredient_count = 0
                for i in range(1, 21):
                    ingredient = meal.get(f'strIngredient{i}')
                    # The API may return None or an empty string for missing ingredients
                    if ingredient and ingredient.strip():
                        ingredient_count += 1
                
                # Update the minimum if a lower count is found
                if ingredient_count < min_ingredients:
                    min_ingredients = ingredient_count
                    least_ingredient_meal = meal

    # Display results
    if least_ingredient_meal:
        print("\n" + "="*30)
        print("MEAL WITH LEAST INGREDIENTS")
        print("="*30)
        print(f"Name: {least_ingredient_meal['strMeal']}")
        print(f"Category: {least_ingredient_meal['strCategory']}")
        print(f"Area: {least_ingredient_meal['strArea']}")
        print(f"Number of Ingredients: {min_ingredients}")
        print("\nIngredients:")
        for i in range(1, 21):
            ing = least_ingredient_meal.get(f'strIngredient{i}')
            meas = least_ingredient_meal.get(f'strMeasure{i}')
            if ing and ing.strip():
                print(f"- {ing} ({meas})")
        
        print("\nInstructions:")
        print(least_ingredient_meal['strInstructions'])
    else:
        print("No meals found.")

if __name__ == "__main__":
    find_meal_with_least_ingredients()