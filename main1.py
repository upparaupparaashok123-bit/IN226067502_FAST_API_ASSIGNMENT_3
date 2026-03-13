from fastapi import FastAPI, HTTPException

app = FastAPI()

# 1️⃣ Products list (make sure every product has price and in_stock)
products = [
    {"id":1,"name":"Notebook","price":50,"category":"Stationery","in_stock":True},
    {"id":2,"name":"Mouse","price":500,"category":"Electronics","in_stock":True},
    {"id":3,"name":"USB Hub","price":699,"category":"Electronics","in_stock":True},
    {"id":4,"name":"Pen Set","price":120,"category":"Stationery","in_stock":False}
]

# 2️⃣ GET all products
@app.get("/products")
def get_products():
    return products

# 3️⃣ POST product
@app.post("/products")
def add_product(name: str, price: int, category: str, in_stock: bool):
    new_id = max(p["id"] for p in products) + 1
    new_product = {"id": new_id, "name": name, "price": price, "category": category, "in_stock": in_stock}
    products.append(new_product)
    return new_product

# 4️⃣ PUT product
@app.put("/products/{product_id}")
def update_product(product_id: int, price: int):
    for p in products:
        if p["id"] == product_id:
            p["price"] = price
            return p
    raise HTTPException(status_code=404, detail={"error": "product not found"})

# 5️⃣ DELETE product
@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    for p in products:
        if p["id"] == product_id:
            products.remove(p)
            return {"message": f"Product '{p['name']}' deleted"}
    raise HTTPException(status_code=404, detail={"error": "product not found"})

# 6️⃣ GET audit (must be above single product)
@app.get("/products/audit")
def products_audit():
    total_products = len(products)
    in_stock_items = [p for p in products if p.get("in_stock", False)]
    in_stock_count = len(in_stock_items)
    out_of_stock_names = [p.get("name") for p in products if not p.get("in_stock", False)]
    total_stock_value = sum(p.get("price",0)*10 for p in in_stock_items)
    most_expensive = max(products, key=lambda x: x.get("price",0))
    return {
        "total_products": total_products,
        "in_stock_count": in_stock_count,
        "out_of_stock_names": out_of_stock_names,
        "total_stock_value": total_stock_value,
        "most_expensive": {"name": most_expensive.get("name"), "price": most_expensive.get("price")}
    }

# 7️⃣ GET single product (must be last)
@app.get("/products/{product_id}")
def get_product(product_id: int):
    for p in products:
        if p["id"] == product_id:
            return p
    raise HTTPException(status_code=404, detail={"error": "product not found"})