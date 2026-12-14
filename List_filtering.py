def filter_list(l):
    filtered_list = []
    for ele in l:
        if(type(ele) == str):
            continue
        filtered_list.append(ele)
    return filtered_list
    