## Bug 1 - bug1.js
**Prompt Used**: "This code throws an error / doesn't behave as expected. Can you identify and explain the issue and how to fix it?" (With Node.js error: `SyntaxError: Unexpected token '{'`)
**AI Diagnosis**: In the `if` statement (`if (order.delivered && order.quantity > 0 {`), the closing parenthesis `)` is missing before `{`, so JavaScript fails to parse the file.
**Suggested Fix**: Add the missing closing parenthesis: `if (order.delivered && order.quantity > 0) {`.
**Alternative Fixes Tested**: None (syntax error has a single direct fix).
**Result**: Fix works as expected; prints `Total delivered: 68`.

## Bug 2 - bug2.js
**Prompt Used**: "This code throws an error / doesn't behave as expected. Can you identify and explain the issue and how to fix it?" (Expected `108`, actual output `118`.)
**AI Diagnosis**: Due to operator precedence, multiplication (`*`) executes before addition (`+`), so `subtotal + deliveryFee * (1 - discountRate)` discounts only `deliveryFee` (`20`) instead of the full invoice (`100 + 20 = 120`).
**Suggested Fix**: Wrap the sum in parentheses: `return (subtotal + deliveryFee) * (1 - discountRate);`.
**Alternative Fixes Tested**: Storing the sum in a variable (`const total = subtotal + deliveryFee; return total - total * discountRate;`). Both alternatives produce `108`; the parenthesized expression is kept because it is shorter and clearer.
**Result**: Fix works as expected; prints `Final invoice: 108`.

## Bug 3 - bug3.py
**Prompt Used**: "This code throws an error / doesn't behave as expected. Can you identify and explain the issue and how to fix it?" (With Python traceback: `ZeroDivisionError: division by zero` at `return round(total / count, 2)`.)
**AI Diagnosis**: When none of the orders have `status == "delivered"`, the `delivered` list is empty, making `count` equal to `0` and causing `total / count` to raise a `ZeroDivisionError`.
**Suggested Fix**: Add an explicit guard before dividing: `if count == 0: return 0.0`.
**Alternative Fixes Tested**: Wrapping the division in `try ... except ZeroDivisionError: return 0.0`. Both return `0.0` for the sample input; the explicit `if count == 0:` guard is preferred because it prevents the error proactively and stays easier to read.
**Result**: Fix works as expected; prints `Average delivered order value: 0.0`.

## Bug 4 - bug4.py
**Prompt Used**: "This code throws an error / doesn't behave as expected. Can you identify and explain the issue and how to fix it?" (For `n=2`, returns 3 items instead of 2; for `n=4`, returns 5 items with `T-104` duplicated at the front.)
**AI Diagnosis**: `start = len(items) - n - 1` is an off-by-one error. It starts one index too early, returning an extra element, and when `n == len(items)`, `start` becomes `-1`, causing Python negative indexing to wrap around and repeat the last element.
**Suggested Fix**: Change `start` to `start = max(0, len(items) - n)`.
**Alternative Fixes Tested**: Replacing the loop with Python slicing `return items[-n:]` (after checking `if n <= 0: return []`). Both return `['T-103', 'T-104']` for `n=2` and `['T-101', 'T-102', 'T-103', 'T-104']` for `n=4`; `max(0, len(items) - n)` keeps the original loop logic explicit and safe even when `n > len(items)`.
**Result**: Fix works as expected for both `n=2` and `n=4`.

## Bug 5 - bug5.c
**Prompt Used**: "This code throws an error / doesn't behave as expected. Can you identify and explain the issue and how to fix it?" (Expected sum `150`, actual output `30`.)
**AI Diagnosis**: When an array is passed to `sum_array(int nums[])`, it decays to a pointer (`int *`). On a 64-bit system, `sizeof(nums)` returns the pointer size (8 bytes) instead of the array size (20 bytes), so `length` becomes `8 / 4 = 2` and only the first two elements (`10 + 20`) are summed.
**Suggested Fix**: Pass the array length explicitly as a parameter (`int sum_array(int nums[], int length)`) and compute `int length = sizeof(deliveries) / sizeof(deliveries[0]);` inside `main` before calling `sum_array(deliveries, length)`.
**Alternative Fixes Tested**: Considered using a sentinel value (such as `-1`) to mark the end of the array, but rejected it because valid delivery values can overlap with arbitrary numbers and passing `length` explicitly is safer and standard in C.
**Result**: Fix works as expected; prints `Actual sum: 150`.
