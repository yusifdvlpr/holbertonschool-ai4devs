## Bug 1 - bug1.js
**Intended Behavior**: Calculate the total revenue from all delivered orders with a positive quantity.
**Issue Type**: Syntax error.
**Notes**: A missing closing parenthesis in the `if` condition prevents the script from parsing and running.

## Bug 2 - bug2.js
**Intended Behavior**: Sum order items, add the delivery fee, and apply the discount rate to the full invoice amount (108 for the sample input).
**Issue Type**: Logical error.
**Notes**: Due to operator precedence, the discount is applied only to `deliveryFee` instead of `(subtotal + deliveryFee)`, producing 118 instead of 108.

## Bug 3 - bug3.py
**Intended Behavior**: Return the average value of delivered orders rounded to 2 decimal places, or 0.0 when no orders are delivered.
**Issue Type**: Runtime exception.
**Notes**: When the filtered `delivered` list is empty, `total / count` raises a `ZeroDivisionError`.

## Bug 4 - bug4.py
**Intended Behavior**: Return the last `n` items from a list in their original order.
**Issue Type**: Off-by-one error.
**Notes**: `start = len(items) - n - 1` returns one extra item and wraps around with index `-1` when `n == len(items)`.

## Bug 5 - bug5.c
**Intended Behavior**: Sum all integers in the `deliveries` array and return 150.
**Issue Type**: Misuse of data types or libraries.
**Notes**: Inside `sum_array`, the array parameter decays to a pointer, so `sizeof(nums) / sizeof(nums[0])` evaluates pointer size instead of array length.
