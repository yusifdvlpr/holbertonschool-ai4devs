function calculateDeliveredTotal(orders) {
  let total = 0;

  for (let i = 0; i < orders.length; i++) {
    const order = orders[i];
    if (order.delivered && order.quantity > 0 {
      total += order.quantity * order.unitPrice;
    }
  }

  return total;
}

const sampleOrders = [
  { shop: "Port Baku Cafe", delivered: true, quantity: 4, unitPrice: 12 },
  { shop: "Fountain Square Brew", delivered: false, quantity: 3, unitPrice: 15 },
  { shop: "28 Mall Roast", delivered: true, quantity: 2, unitPrice: 10 },
];

console.log("Total delivered:", calculateDeliveredTotal(sampleOrders));
