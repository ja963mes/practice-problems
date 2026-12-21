def disemvowel(string_):
    table = str.maketrans("","", "aeiouAEIOU")
    clean_text = string_.translate(table)
    print(clean_text)

disemvowel("No offense but,\nYour writing is among the worst I've ever read")