def persistence(n):
    counter = 0
    is_single = False
    holder = []
    
    if(n < 10):
        is_single = True
    
    while(not is_single):
        while(n != 0):
            holder.append(n % 10)
            n = n // 10
        n = 1
        for ele in holder:
            n *= ele

        counter += 1
        holder.clear()
        if(n < 10):
            is_single = True
    return counter
