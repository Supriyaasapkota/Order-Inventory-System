import json

def process_order(products, order):
    # checking if order is empty 
    if not order["items"]:
        return {"status": "error", "message": "No items in the order."}

    #in oneorder there can be same product id many times so we add -basically to handle duplicates
    
    order_items = {}
    for item in order["items"]:
        p_id = item["product_id"]
        if p_id in order_items:
            order_items[p_id] += item["quantity"]
        else:
            order_items[p_id] = item["quantity"]

    # Validations,checking  if product or stock exist
    for p_id, requested_qty in order_items.items():
        found = False
        for p in products:
            if p["product_id"] == p_id:
                found = True
                if p["stock"] < requested_qty: #p[stock]<requested quantity then 
                    return {"status": "error", "message": f"Insufficient stock for {p['name']}."}
        
        if not found: #if product not found then we return 
            return {"status": "error", "message": f"Product {p_id} not found."}

    #Deduct Stock 
    for p_id, requested_qty in order_items.items():
        for p in products:
            if p["product_id"] == p_id:
                p["stock"] -= requested_qty # pstock= pstock-requestedquantity

    return {
        "status": "success", 
        "message": "Order processed successfully", 
        "updated_stock": products
    }


products_list = [
    { "product_id": "P1", "name": "Shampoo",    "stock": 10 },
    { "product_id": "P2", "name": "Soap",       "stock": 20 },
    { "product_id": "P3", "name": "Toothpaste", "stock": 15 }
]

customer_order = {
    "order_id": "O1001",
    "items": [
        { "product_id": "P1", "quantity": 2 },
        { "product_id": "P2", "quantity": 5 }
    ]
}


result = process_order(products_list, customer_order)
print(result)