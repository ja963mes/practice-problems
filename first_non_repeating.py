def first_non_repeating_letter(s):
    copy = s.lower()
    if s == '':
        return ''
    for i in range(len(s)):
        if(copy.count(s[i].lower()) == 1):
            return s[i]
    return ''

print(first_non_repeating_letter('Who is my widdle silly mopy doggy then?'))