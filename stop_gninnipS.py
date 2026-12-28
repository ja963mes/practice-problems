def spin_words(sentence):
    arr = sentence.split(" ")
    for i in range(len(arr)):
        if(len(arr[i]) >= 5):
            arr[i] = "".join(reversed(arr[i]))
    return " ".join(arr)   

print(spin_words("This is a test"))