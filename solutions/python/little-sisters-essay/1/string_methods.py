def capitalize_title(title : str) -> str:

    title = title.title()
    return title


def check_sentence_ending(sentence : str) -> str:

    return True if sentence[-1] in ('.') else False


def clean_up_spacing(sentence : str) -> str:

    return sentence.strip()


def replace_word_choice(sentence : str, old_word : str, new_word : str) -> str:

    return sentence.replace(old_word, new_word)