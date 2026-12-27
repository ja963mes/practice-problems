def climbingStars(num):
        if num <= 1:
                return 1
        else:
                return (climbingStars(num-1) + climbingStars(num-2))
print(climbingStars(8))