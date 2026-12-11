def difference(arr1, arr2):

    return list(set(arr1) ^ set(arr2))

print(difference([1, 2, 3], [3, 4, 5]))