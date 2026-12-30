from sets_categories_data import (VEGAN,
                                  VEGETARIAN,
                                  KETO,
                                  PALEO,
                                  OMNIVORE,
                                  ALCOHOLS,
                                  SPECIAL_INGREDIENTS)


def clean_ingredients(dish_name : str, dish_ingredients : list) -> tuple:

    return (dish_name, set(dish_ingredients))

def check_drinks(drink_name : str, drink_ingredients : list) -> str:

    for ingredient in drink_ingredients:

        if ingredient in ALCOHOLS:
            return f"{drink_name} Cocktail"
            
    return f"{drink_name} Mocktail"

def categorize_dish(dish_name : str, dish_ingredients : set) -> str:

    if dish_ingredients.issubset(VEGAN):
        return f"{dish_name}: VEGAN"

    elif dish_ingredients.issubset(VEGETARIAN):
        return f"{dish_name}: VEGETARIAN"

    elif dish_ingredients.issubset(PALEO):
        return f"{dish_name}: PALEO"

    elif dish_ingredients.issubset(KETO):
        return f"{dish_name}: KETO"

    else:
        return f"{dish_name}: OMNIVORE"

def tag_special_ingredients(dish : tuple) -> tuple:

    allergens = set(dish[1]).intersection(SPECIAL_INGREDIENTS)

    return (dish[0], allergens)

def compile_ingredients(dishes : list) -> set:

    return set().union(*dishes)

def separate_appetizers(dishes : list, appetizers : list) -> list:

    return list( set(dishes) - set(appetizers) )

def singleton_ingredients(dishes : list, intersection : set) -> set:

    return compile_ingredients(dishes) - intersection