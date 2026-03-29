"""write a program that inputs strings from the user until the user enters quit"""

def duplicate_string_detector():
    text_list = []
    while True:
        text = input("Enter a string until enter quit: ")
        if text == 'quit':
            break
        else:
            text_list.append(text)
            continue
    text_list_len = len(text_list)
    text_list_set = set(text_list)
    text_list_set_len = len(text_list_set)
    if text_list_len == text_list_set_len:
        return print("There were no duplicates")
    else:
        return print("There were duplicates")


duplicate_string_detector()

