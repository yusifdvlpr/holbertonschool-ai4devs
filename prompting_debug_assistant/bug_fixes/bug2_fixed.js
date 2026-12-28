function calculateInvoiceTotal(items, deliveryFee, discountRate) {
  let subtotal = 0;

  for (const item of items) {
    subtotal += item.qty * item.price;
  }

  if (discountRate > 0) {
    return (subtotal + deliveryFee) * (1 - discountRate);
  }

  return subtotal + deliveryFee;
}

const orderItems = [
  { name: "19L Water Bottle", qty: 5, price: 12 },
  { name: "Espresso Beans 1kg", qty: 1, price: 40 },
];

const discounted = calculateInvoiceTotal(orderItems, 20, 0.1);
const noDiscount = calculateInvoiceTotal(orderItems, 20, 0);
console.assert(discounted === 108, "Expected 108");
console.assert(noDiscount === 120, "Expected 120");
console.log("Final invoice:", discounted);
console.log("Without discount:", noDiscount);
