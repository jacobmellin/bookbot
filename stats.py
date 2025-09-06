def get_num_words(input):
    return len(input.split())

def get_char_occurences(input_string):
    char_occurences = {}
    for input_char in input_string:
        lc = input_char.lower()
        if not lc in char_occurences:
            char_occurences[lc] = 1
        else:
            char_occurences[lc] += 1
    return char_occurences

def sort_on_occurence_dict(occ):
    return occ["num"]

def get_list_of_char_occurences(char_occurences):
    list_of_char_occurences = []
    for oc in char_occurences:
        if not oc.isalpha():
            continue
        list_of_char_occurences.append({
            "char" : oc,
            "num": char_occurences[oc]
        })

    list_of_char_occurences.sort(reverse=True, key=sort_on_occurence_dict)
    return list_of_char_occurences
