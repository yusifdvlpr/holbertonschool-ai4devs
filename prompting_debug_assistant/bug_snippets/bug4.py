def get_last_n_items(items, n):
    if n <= 0:
        return []

    result = []
    start = len(items) - n - 1
    for i in range(start, len(items)):
        result.append(items[i])

    return result


if __name__ == "__main__":
    tickets = ["T-101", "T-102", "T-103", "T-104"]
    print("Last 2:", get_last_n_items(tickets, 2))
    print("Last 4:", get_last_n_items(tickets, 4))
