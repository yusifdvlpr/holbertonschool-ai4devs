def average_order_value(orders):
    delivered = [order for order in orders if order["status"] == "delivered"]
    total = sum(order["amount"] for order in delivered)
    count = len(delivered)

    return round(total / count, 2)


if __name__ == "__main__":
    today_orders = [
        {"shop": "Old City Coffee", "status": "cancelled", "amount": 45.0},
        {"shop": "Sahil Roasters", "status": "pending", "amount": 60.0},
    ]
    avg = average_order_value(today_orders)
    print(f"Average delivered order value: {avg}")
