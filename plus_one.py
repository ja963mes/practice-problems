def plusOne(digits):
    num = int("".join(map(str,digits)))
    num += 1
    numArr = list(str(num))
    numArr = list(map(int, numArr))
    return numArr

print(plusOne([1,2,4]))