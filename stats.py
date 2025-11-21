def get_num_words(text):
    words = text.split()
    return len(words)

def char_count(text):
    count_dict = {}
    text = text.lower()

    for char in text:
        if char in count_dict:
            count_dict[char] += 1
        else:
            count_dict[char] = 1

    return count_dict

def sort_char_dictionary(dict):

    def sort_on(items):
        return items["num"]

    list_of_dictionaries = []

    for key in dict:
        list_dict = {
            "char": key,
            "num": dict[key],
        }
        list_of_dictionaries.append(list_dict)

    list_of_dictionaries.sort(reverse=True, key=sort_on)

    return list_of_dictionaries

