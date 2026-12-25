def create_inventory(items : list) -> dict:

    blank_dict = {}

    for i in items:

        if i not in blank_dict:

            blank_dict[i] = 1

        else:
            blank_dict[i] += 1

    return blank_dict
    
def add_items(inventory : dict, items : list) -> dict:

    for i in items:

        if i in inventory:

            inventory[i] += 1

        else:

            inventory[i] = 0
            inventory[i] += 1

    return inventory

def decrement_items(inventory : dict, items : list) -> dict:

    for i in items:

        if i in inventory:

            inventory[i] -= 1
            inventory[i] = max(0, inventory[i])

    return inventory


def remove_item(inventory : dict, item : str) -> dict:

    if item in inventory:

        inventory.pop(item)
        return inventory

    else:

        return inventory


def list_inventory(inventory : dict) -> list[tuple]:

        return [(k, v) for k, v in inventory.items() if v != 0]