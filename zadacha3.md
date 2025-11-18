
Создание индексов для полей category и price в коллекции products
```
db.products.createIndex({ category: 1 })
```
```
db.products.createIndex({ price: 1 })
```

Выборка телефонов дешевле 30 000 рублей, сортировка по цене (explain)
```
db.products.find({
  category: "телефоны",
  price: { $lt: 30000 }
}).sort({ price: 1 }).explain("executionStats")
```
