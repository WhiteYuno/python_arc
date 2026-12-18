def exchange_money(budget, exchange_rate : float) -> float:

    """ Default currency is in USD so budget is in USD while exchange is in euros """

    return budget / exchange_rate

def get_change(budget, exchanging_value : float) -> float:

    """ Returns amount of money that is left from the budget. """

    return float(budget - exchanging_value)

def get_value_of_bills(denomination, number_of_bills : int) -> int:

    """ Returns only the total value of the bills (excluding fractional amounts) that the booth would give back."""

    return int(denomination * number_of_bills)

def get_number_of_bills(amount : float, denomination : int) -> int:

    """ This function calculates and returns the number of currency units (bills) that can be obtained from the given amount. """

    return int(amount // denomination)

def get_leftover_of_bills(amount : float, denomination: int) -> int:

    """  This function calculates and returns the leftover amount that cannot be
    returned from starting amount, due to the currency denomination. """

    return round (amount - get_value_of_bills(denomination, get_number_of_bills(amount, denomination) ), 2)

def exchangeable_value(budget : float, exchange_rate : float, spread : int, denomination: int) -> int:


    """ This function calculates and returns the maximum value of the new currency after
    determining the exchange rate plus the spread. """
    
    actual_exchange_rate = exchange_rate + (exchange_rate * (spread / 100))

    exchanged_amount = budget / actual_exchange_rate

    number_of_bills = get_number_of_bills(exchanged_amount, denomination)

    return get_value_of_bills(denomination, number_of_bills)