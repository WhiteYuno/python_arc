def get_rounds(number : int) -> list:

    return [number, number + 1, number + 2]


def concatenate_rounds(rounds_1 : list, rounds_2 : list) -> list:

    rounds_1 , rounds_2 = list(rounds_1) , list(rounds_2)

    return rounds_1 + rounds_2


def list_contains_round(rounds : list, number : int) -> bool:

    return True if number in list(rounds) else False


def card_average(hand : list) -> float:

    return float( sum( list(hand) ) / len(hand) )

def approx_average_is_average(hand : list) -> bool:

    average_of_the_extremes = (hand[0] + hand[-1]) / 2

    middle_card = hand[len(hand) // 2]

    average = card_average(hand)

    return average_of_the_extremes == average or middle_card == average

def average_even_is_average_odd(hand : list) -> bool:

    hand = list(hand)

    even_hand = hand[0::2]
    odd_hand = hand[1::2]

    return True if card_average(even_hand) == card_average(odd_hand) else False

def maybe_double_last(hand : list) -> list:

    hand = list(hand)

    if hand[-1] == 11:
        hand[-1] = hand[-1]*2
        return hand

    else:
        return hand