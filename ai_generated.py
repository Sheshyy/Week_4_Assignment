def sort_dicts_ai(dict_list):
    return sorted(dict_list, key=lambda d: d.get("age", float("inf")))

if __name__ == "__main__":
    data = [
        {"name": "alice", "age": 30},
        {"name": "bob"},
        {"name": "charlie", "age": 25}
    ]
    print("Original:", data)
    print("Sorted by age:", sort_dicts_ai(data))
