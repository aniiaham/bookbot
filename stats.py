def get_num_words(text):
    words = text.split()
    return len(words)

def number_of_each_character(text):
    letter_count = {}
    characters = text.lower()
    for char in characters:
        if char in letter_count:
            letter_count[char] += 1 
        else:
            letter_count[char] = 1
    return letter_count

def sort_on(items):
    return items["num"]

def sorted_list(characters):
    new_list = []
    for char, amount in characters.items():
        if char.isalpha():
            new_dist = {"char": char, "num": amount}
            
            new_list.append(new_dist)
    
        
    result = sorted(new_list, reverse=True, key=sort_on)
    return result