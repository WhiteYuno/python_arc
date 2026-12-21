def add_prefix_un(word: str) -> str:

    return f'un{word}'

def make_word_groups(vocab_words : list[str] ) -> str:

    first = vocab_words[0]
    result = [first]
    
    for pre in vocab_words[1: ]:
        result.append(first + pre)

    result = " :: ".join( result )

    return f"{result}"
    
def remove_suffix_ness(word : str) -> str:

    if word.endswith('iness'):
        word = word.removesuffix('iness')
        return f'{word}y'

    else:
        word = word.removesuffix('ness')
        return word

def adjective_to_verb(sentence : str, index : int) -> str:

    sentence = sentence.split()
    sentence = list(sentence)

    if sentence[index][-1] in ('.', ',', ':', '?', '!'):
        return f"{sentence[index][:-1]}en"

    else:
        return f"{sentence[index]}en"
