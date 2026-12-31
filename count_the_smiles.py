def count_smileys(arr):
    count = 0
    for i in range(len(arr)):
        subject = arr[i]
        if len(subject) in (2, 3) and subject[0] in ":;":
            if len(subject) == 2 or subject[1] in "-~":
                if subject[-1] in ")D":
                    count += 1
    return count

print(count_smileys([';]', ':[', ';*', ':$', ';-D']))