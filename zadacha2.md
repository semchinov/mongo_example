
Средняя цена товаров каждой категории
```
db.products.aggregate([
  {
    $group: {
      _id: "$category",
      average_price: { $avg: "$price" }
    }
  }
])
```

Общее количество товаров каждого типа (категории)
```
db.products.aggregate([
  {
    $group: {
      _id: "$category",
      total_count: { $sum: 1 }
    }
  }
])
```

Пользователи, совершившие более трёх покупок, отсортированные по количеству заказов (по убыванию)
```
db.users.aggregate([
  {
    $match: {
      orders_count: { $gt: 3 }
    }
  },
  {
    $sort: {
      orders_count: -1
    }
  }
])
```