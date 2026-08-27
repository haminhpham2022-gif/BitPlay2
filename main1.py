def odd_occuring_twice(arr):
    xor_all = 0
    for num in arr:
        xor_all^num

    set_bit = xor_all & -xor_all 
    group1, group2 = 0,0
    for num in arr:
        if num & set_bit:
            group1^= num
        else:
            group2^=num

    if arr.count(group1)==2:
        return group1
    else:
        return group2

output = odd_occuring_twice([5, 6, 5, 6, 9, 9, 6])
print(f"odd occuring twice: {output}")