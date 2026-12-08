use practice;

db.orders.insertMany([
  {
    status: "paid",
    customer: { id: 15, name: "Пользователь 15" },
    items: [
      { productId: 3, name: "Товар 3", quantity: 2, price: 412.50 },
      { productId: 8, name: "Товар 8", quantity: 1, price: 525.00 }
    ]
  },
  {
    status: "shipped",
    customer: { id: 15, name: "Пользователь 15" },
    items: [
      { productId: 10, name: "Товар 10", quantity: 1, price: 113.70 }
    ]
  }
]);

db.orders.createIndex({ "customer.id": 1 });

print("Документов в orders:", db.orders.countDocuments());