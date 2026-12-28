def average_order_value(orders):
    delivered = [order for order in orders if order["status"] == "delivered"]
    total = sum(order["amount"] for order in delivered)
    count = len(delivered)

    if count == 0:
        return 0.0

    return round(total / count, 2)


if __name__ == "__main__":
    today_orders = [
        {"shop": "Old City Coffee", "status": "cancelled", "amount": 45.0},
        {"shop": "Sahil Roasters", "status": "pending", "amount": 60.0},
    ]
    mixed_orders = [
        {"shop": "Old City Coffee", "status": "delivered", "amount": 40.0},
        {"shop": "Sahil Roasters", "status": "delivered", "amount": 60.0},
        {"shop": "Bayil Espresso", "status": "cancelled", "amount": 25.0},
    ]
    avg_empty = average_order_value(today_orders)
    avg_mixed = average_order_value(mixed_orders)
    assert avg_empty == 0.0
    assert avg_mixed == 50.0
    print(f"Average delivered order value (empty): {avg_empty}")
    print(f"Average delivered order value (mixed): {avg_mixed}")
