def add_me_to_the_queue(express_queue : list, normal_queue : list, ticket_type : int, person_name : str) -> list:

    empty_slots = []

    if ticket_type == 1:

        empty_slots.extend(express_queue) , empty_slots.append(person_name)
        return empty_slots

    elif ticket_type == 0:

        empty_slots.extend(normal_queue), empty_slots.append(person_name)
        return empty_slots

    else:
        return "Only 1 or 0 pal"

def find_my_friend(queue : list, friend_name : str) -> int:

    return queue.index(friend_name)

def add_me_with_my_friends(queue : list, index : int, person_name : str) -> list:

    queue.insert(index, person_name)
    return queue

def remove_the_mean_person(queue : list, person_name : str) -> list:

    queue.remove(person_name)
    return queue

def how_many_namefellows(queue : list, person_name : str) -> int:

    return queue.count(person_name)

def remove_the_last_person(queue : list) -> str:

    return queue.pop()

def sorted_names(queue : list) -> list:

    return sorted(queue)