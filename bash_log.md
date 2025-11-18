
### Install MongoDB
```bash
docker pull mongo:7
```

```bash
docker run -d \
  --name mongo-local \
  -p 27017:27017 \
  mongo:7
```

```bash
docker ps
```

```bash
mongosh "mongodb://localhost:27017"
```

```bash
use shop_db
```