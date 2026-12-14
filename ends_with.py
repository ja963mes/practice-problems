def solution(text, ending):
    key = True
    i = -1
    for char in ending [::-1]:
        if(len(text) < len(ending)):
            return False
        if(text[i] != char):
            return False
        i-=1

    return True

solution("sumo", "ai")