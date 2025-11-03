def sort_dicts_manual(data, key):
    sorted_list = []
    for item in data:
        # if the key is missing, treat it as a large value so it goes last
        if key not in item:
            item[key] = 999999
        sorted_list.append(item)

    # simple bubble sort logic
    n = len(sorted_list)
    for i in range(n):
        for j in range(0, n - i - 1):
            if sorted_list[j][key] > sorted_list[j + 1][key]:
                sorted_list[j], sorted_list[j + 1] = sorted_list[j + 1], sorted_list[j]

    return sorted_list


# test the function
data = [
    {"name": "alice", "age": 30},
    {"name": "bob"},
    {"name": "charlie", "age": 25}
]

print("Original:", data)
print("Sorted by age:", sort_dicts_manual(data, "age"))
