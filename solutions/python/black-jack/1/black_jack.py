def value_of_card(card: str) -> int:

    card = card.strip().upper()

    if card in ('K', 'J', 'Q'):
        return 10

    elif card in ('2', '3', '4', '5', '6', '7', '8', '9', '10'):
        return int(card)

    elif card == 'A':
        return 1

    else:
        return "_"

def higher_card(card_one: str, card_two: str) -> str:

    card_one = card_one.strip().upper()
    card_two = card_two.strip().upper()

    if value_of_card(card_one) > value_of_card(card_two):
        return card_one

    elif value_of_card(card_two) > value_of_card(card_one):
        return card_two

    elif value_of_card(card_one) == value_of_card(card_one):
        return card_one, card_two


def value_of_ace(card_one: str, card_two: str) -> int:

    if card_one == 'A' or card_two == 'A':
        return 1

    elif ( value_of_card(card_one) + value_of_card(card_two) ) > 10:
        return 1

    else:
        return 11


def is_blackjack(card_one : str, card_two: str) -> bool:

    if (card_one == 'A' and value_of_card(card_two) == 10) or (value_of_card(card_one) == 10 and card_two == 'A'):
        return True

    else:
        return False


def can_split_pairs(card_one : str, card_two: str) -> bool:

    if value_of_card(card_one) == value_of_card(card_two):
        return True

    else:
        return False


def can_double_down(card_one: str, card_two: str) -> bool:

    if ( value_of_card(card_one) + value_of_card(card_two) ) in (9, 10, 11):
        return True

    else:
        return False

print(can_double_down('10', '2'))