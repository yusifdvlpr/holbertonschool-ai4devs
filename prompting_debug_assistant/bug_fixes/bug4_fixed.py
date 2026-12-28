def get_last_n_items(items, n):
    if n <= 0:
        return []

    result = []
    start = max(0, len(items) - n)
    for i in range(start, len(items)):
        result.append(items[i])

    return result


if __name__ == "__main__":
    tickets = ["T-101", "T-102", "T-103", "T-104"]
    last_2 = get_last_n_items(tickets, 2)
    last_4 = get_last_n_items(tickets, 4)
    last_6 = get_last_n_items(tickets, 6)
    last_0 = get_last_n_items(tickets, 0)
    assert last_2 == ["T-103", "T-104"]
    assert last_4 == ["T-101", "T-102", "T-103", "T-104"]
    assert last_6 == ["T-101", "T-102", "T-103", "T-104"]
    assert last_0 == []
    print("Last 2:", last_2)
    print("Last 4:", last_4)
    print("Last 6:", last_6)
    print("Last 0:", last_0)
