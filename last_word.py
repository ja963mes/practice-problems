def lengthOfLastWord(s):
    arr = s.split()
    return len(arr[-1])

print(lengthOfLastWord("luffy is still joyboy"))