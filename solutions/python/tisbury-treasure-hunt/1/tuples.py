def get_coordinate(record : tuple) -> str:

    return record[1]

def convert_coordinate(coordinate : str) -> tuple:

    return tuple(coordinate)


def compare_records(azara_record : tuple, rui_record : tuple) -> bool:

    return True if tuple(azara_record[1]) == rui_record[1] else False


def create_record(azara_record : tuple, rui_record : tuple) -> tuple: #or str

    return (azara_record + rui_record) if tuple(azara_record[1]) == rui_record[1] else "not a match"


def clean_up(combined_record_group : tuple) -> str:

    report = ""

    for record in combined_record_group:

        new_record = (record[0], record[2], record[3], record[4])

        report += str(new_record) + "\n"

    return report