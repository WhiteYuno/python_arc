def round_scores(student_scores : list[float]) -> list[int]:

    result = [round(i) for i in student_scores]
    return result


def count_failed_students(student_scores : list[int]) -> int:

    counter = 0

    for i in student_scores:

        if i <= 40:

            counter += 1
            
    return counter


def above_threshold(student_scores : list[int], threshold : int) -> list[int]:

    empty_roster = []

    for i in student_scores:

        if i >= threshold:

            empty_roster.append(i)
    
    return empty_roster


def letter_grades(highest : int) -> list[int]:

    empty_score_board = []

    for i in range(41, 41 + ( (highest-40) // 4) * 4 , ( (highest-40) // 4) ):

        empty_score_board.append(i)
    
    return empty_score_board


def student_ranking(student_scores : list, student_names : list[str]) -> list[str]:

    result = []

    for rank, (name, score) in enumerate(zip(student_names, student_scores) , start=1):

        result.append(f"{rank}. {name}: {score}")

    return result

def perfect_score(student_info : list[list[str, int]]) -> list:

    for student in student_info:
        
        if student[1] == 100:
            
            return student
        
    return []
