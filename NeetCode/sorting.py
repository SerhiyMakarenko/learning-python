arr = [5, 4, 7, 3, 8]
arr.sort()
print(arr)

arr.sort(reverse=True)
print(arr)

arr = ["bob", "alice", "jane", "doe"]
arr.sort()
print(arr)

arr.sort(key=lambda x: len(x))
print(arr)

arr = [i for i in range(5)]
print(arr)

arr = [i + i for i in range(5)]
print(arr)

# 2-D lists
arr = [[0] * 4 for i in range(4)]
print(arr)

# This won't work for 2-D array
arr = [[0] * 4] * 4
print(arr)