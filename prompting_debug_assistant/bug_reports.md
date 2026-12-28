## Bug Report - bug1.js (fixed: bug1_fixed.js)
- **Summary**: Syntax error caused by an unclosed `if` condition prevented the script from parsing and running.
- **Root Cause**: The closing parenthesis `)` was omitted in `if (order.delivered && order.quantity > 0 {`, causing Node.js to throw `SyntaxError: Unexpected token '{'`.
- **Resolution**:
  - *AI-generated fix*: Added the missing closing parenthesis to complete the condition.
  - *Manual fixes*: Added `console.assert` checks for both the sample orders (`68`) and an empty array (`0`).
- **Before**: `if (order.delivered && order.quantity > 0 {`
- **After**: `if (order.delivered && order.quantity > 0) {`
- **Lesson Learned**: Check delimiter pairing (`()`, `{}`, `[]`) first when the runtime reports an unexpected token right at the start of a block.

## Bug Report - bug2.js (fixed: bug2_fixed.js)
- **Summary**: Logical error in discount calculation produced `118` instead of `108` with no runtime crash.
- **Root Cause**: Due to operator precedence (`*` executes before `+`), `subtotal + deliveryFee * (1 - discountRate)` applied the 10% discount only to `deliveryFee` (`20`) instead of the full invoice (`100 + 20 = 120`).
- **Resolution**:
  - *AI-generated fix*: Wrapped `subtotal + deliveryFee` in parentheses before multiplying by `(1 - discountRate)`.
  - *Manual fixes*: Added an assertion for the zero-discount edge case (`120`) alongside the discounted total check (`108`).
- **Before**: `return subtotal + deliveryFee * (1 - discountRate);`
- **After**: `return (subtotal + deliveryFee) * (1 - discountRate);`
- **Lesson Learned**: Never rely on implicit operator precedence in financial formulas—use explicit parentheses and verify with hand-calculated expected totals.

## Bug Report - bug3.py (fixed: bug3_fixed.py)
- **Summary**: Runtime `ZeroDivisionError` occurred when averaging an empty list of delivered orders.
- **Root Cause**: When no orders matched `status == "delivered"`, `count = len(delivered)` evaluated to `0`, making `total / count` divide by zero.
- **Resolution**:
  - *AI-generated fix*: Added an early return guard (`if count == 0: return 0.0`) before the division.
  - *Manual fixes*: Added a mixed-orders test case (expected `50.0`) and `assert` statements to validate both normal and empty-delivered cases.
- **Before**: `return round(total / count, 2)`
- **After**: `if count == 0: return 0.0` (followed by `return round(total / count, 2)`)
- **Lesson Learned**: Always guard division operations against zero denominators when working with filtered or dynamic datasets.

## Bug Report - bug4.py (fixed: bug4_fixed.py)
- **Summary**: Off-by-one loop error returned an extra item for `n=2` and duplicated the last item at the front when `n == len(items)`.
- **Root Cause**: `start = len(items) - n - 1` subtracted one index too many, producing `-1` when `n == len(items)` and triggering Python negative index wrap-around.
- **Resolution**:
  - *AI-generated fix*: Replaced the starting index formula with `start = max(0, len(items) - n)`.
  - *Manual fixes*: Added assertions for `n=6` (`n > len(items)`) and `n=0` in addition to `n=2` and `n=4`.
- **Before**: `start = len(items) - n - 1`
- **After**: `start = max(0, len(items) - n)`
- **Lesson Learned**: Always test boundary inputs (`0`, exact length, and greater than length) on index calculations, especially in Python where negative indices silently wrap around.

## Bug Report - bug5.c (fixed: bug5_fixed.c)
- **Summary**: Misuse of `sizeof` on an array parameter caused `sum_array` to return `30` instead of `150`.
- **Root Cause**: Passing `deliveries` into `sum_array(int nums[])` causes the array to decay to a pointer (`int *`). On a 64-bit system, `sizeof(nums) / sizeof(nums[0])` evaluates `8 / 4 = 2`, summing only the first two elements.
- **Resolution**:
  - *AI-generated fix*: Updated the signature to `sum_array(int nums[], int length)` and computed `length` inside `main` using `sizeof(deliveries) / sizeof(deliveries[0])`.
  - *Manual fixes*: Included `<assert.h>` and added assertions for single-element (`{42}`, `length=1`) and zero-length (`length=0`) calls.
- **Before**: `int sum_array(int nums[]) { int length = sizeof(nums) / sizeof(nums[0]); ... }`
- **After**: `int sum_array(int nums[], int length) { ... }` (called with `length = sizeof(deliveries) / sizeof(deliveries[0])` from `main`)
- **Lesson Learned**: In C, arrays lose their size information when passed to functions—always compute array length in the caller scope and pass it explicitly.
