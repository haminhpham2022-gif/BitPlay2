def odd_occuring_once(arr):
    result = 0
    for num in arr:
        result ^= num
    return result
output = odd_occuring_once([2, 3, 3, 4, 4, 2])
print(f"occuring number is: {output}")