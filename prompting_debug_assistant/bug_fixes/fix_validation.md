## Bug 1 - bug1_fixed.js
- **Input**: 3 sample orders (2 delivered: 4x12 and 2x10, 1 undelivered); empty array `[]`
- **Expected Output**: `68` (and `0` for `[]`)
- **Actual Output**: `Total delivered: 68` ✅
- **Manual Tweaks**: Added `console.assert` checks for normal and empty-list cases.

## Bug 2 - bug2_fixed.js
- **Input**: Items totaling `100`, `deliveryFee=20`, `discountRate=0.1` (and `discountRate=0`)
- **Expected Output**: `108` with discount, `120` without discount
- **Actual Output**: `Final invoice: 108`, `Without discount: 120` ✅
- **Manual Tweaks**: Added a zero-discount edge-case assertion alongside the sample invoice check.

## Bug 3 - bug3_fixed.py
- **Input**: Orders with no delivered items; mixed orders (40.0 delivered, 60.0 delivered, 25.0 cancelled)
- **Expected Output**: `0.0` for empty delivered list, `50.0` for mixed orders
- **Actual Output**: `Average delivered order value (empty): 0.0`, `Average delivered order value (mixed): 50.0` ✅
- **Manual Tweaks**: Added a mixed-orders test case and `assert` checks to verify normal averaging alongside the zero-division guard.

## Bug 4 - bug4_fixed.py
- **Input**: `["T-101", "T-102", "T-103", "T-104"]` with `n=2`, `n=4`, `n=6`, `n=0`
- **Expected Output**: `["T-103", "T-104"]`, full list for `n=4` and `n=6`, `[]` for `n=0`
- **Actual Output**: Matches all 4 expected lists without extra or duplicated elements ✅
- **Manual Tweaks**: Added `n=6` (`n > len(items)`) and `n=0` assertions to confirm `max(0, len(items) - n)` handles boundary cases.

## Bug 5 - bug5_fixed.c
- **Input**: `deliveries = {10, 20, 30, 40, 50}` (`length=5`), single-element `{42}` (`length=1`), `length=0`
- **Expected Output**: `150` (plus assertions passing for `42` and `0`)
- **Actual Output**: `Actual sum: 150` ✅
- **Manual Tweaks**: Added `#include <assert.h>` and checks for single-element and zero-length calls.
