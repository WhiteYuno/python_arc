def get_list_of_wagons(*args) -> list:

    return list(args)

def fix_list_of_wagons(each_wagons_id : list[int], missing_wagons : list[int]) -> list[int]:

    fixed_wagon_list = each_wagons_id

    a,b,*rest = fixed_wagon_list

    fixed_wagon_list = *rest, a, b

    fixed_wagon_list = list(fixed_wagon_list)

    fixed_wagon_list[1:0] = missing_wagons

    return fixed_wagon_list

def add_missing_stops(route : dict, **kwargs : dict) -> dict:

    route.update(stops = list(kwargs.values()))

    return route

def extend_route_information(route : dict, more_route_information : dict) -> dict:

    route.update(more_route_information)

    return route

def fix_wagon_depot(wagons_rows : list[list[tuple]]) -> list[list[tuple]]:

    return [list(group) for group in zip(*wagons_rows)]