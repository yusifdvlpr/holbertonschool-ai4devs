function calculateInvoiceTotal(items, deliveryFee, discountRate) {
  let subtotal = 0;

  for (const item of items) {
    subtotal += item.qty * item.price;
  }

  if (discountRate > 0) {
    return subtotal + deliveryFee * (1 - discountRate);
  }

  return subtotal + deliveryFee;
}

const orderItems = [
  { name: "19L Water Bottle", qty: 5, price: 12 },
  { name: "Espresso Beans 1kg", qty: 1, price: 40 },
];

console.log("Final invoice:", calculateInvoiceTotal(orderItems, 20, 0.1));
