def in_array(array1, array2):
    r = []
    for ele in array1:
        if any(ele in item for item in array2):
            r.append(ele)
    r = list(set(r))
    r.sort()
    return r

a1 = ["arp", "mice", "bull"] 
a2 = ["lively", "alive", "harp", "sharp", "armstrong"]

in_array(a1,a2)