import requests
import string

def simplest_meal():
    url = "https://www.themealdb.com/api/json/v1/1/search.php?f="
    min_ingredients = float('inf')
    simplest_meal = None
    for i in string.ascii_lowercase:
        response = requests.get(url + i)
        data = response.json()
        if data['meals']:
            for meal in data['meals']:
                ingredient_count = sum(1 for j in range(1, 21) if meal.get(f'strIngredient{j}'))
                if ingredient_count < min_ingredients:
                    min_ingredients = ingredient_count
                    simplest_meal = meal
    return simplest_meal, min_ingredients

if __name__ == "__main__":
    meal, min_ingredients = simplest_meal()
    if meal:
        print(f"Meal with the least ingredients: {meal['strMeal']} ({min_ingredients} ingredients)")
    else:
        print("No meals found.")