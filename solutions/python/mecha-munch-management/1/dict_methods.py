from collections.abc import Iterable

def add_item(current_cart: dict, items_to_add: Iterable) -> dict:

    for item in items_to_add:

        current_cart[item] = current_cart.get(item, 0) + 1

    return current_cart

def read_notes(notes : Iterable) -> dict:

    empty_cart = {}

    for review in notes:

        empty_cart[review] = empty_cart.get(review, 0) + 1

    return empty_cart

def update_recipes(ideas : dict, recipe_updates : Iterable) -> dict:

    for dish, ingredients in recipe_updates:

        ideas[dish] = ingredients

    return ideas

def sort_entries(cart : dict) -> dict:

    return dict(sorted(cart.items()))


def send_to_store(cart : dict, aisle_mapping : dict) -> dict:

    cart = dict(sorted(cart.items(), reverse=True))

    for cart_key in cart.keys():

        cart[cart_key] = [cart[cart_key]] + aisle_mapping[cart_key]

    return cart


def update_store_inventory(fulfillment_cart : dict, store_inventory : dict) -> dict:

    for fulfilled_cart_key in fulfillment_cart.keys():

        ordered = fulfillment_cart[fulfilled_cart_key][0]
        stocked = store_inventory[fulfilled_cart_key][0]

        remaining = stocked - ordered

        if remaining > 0:
            store_inventory[fulfilled_cart_key][0] = remaining
        else:
            store_inventory[fulfilled_cart_key][0] = "Out of Stock"

    return store_inventory
