from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import time

app = FastAPI()

# Імітація бази даних
items = {}

class Item(BaseModel):
    name: str
    price: float
    description: str | None = None


# GET всі елементи
@app.get("/items")
def get_items():
    return items


# GET один елемент
@app.get("/items/{item_id}")
def get_item(item_id: int):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")
    return items[item_id]


# POST створити
@app.post("/items")
def create_item(item_id: int, item: Item):
    items[item_id] = item
    return {"message": "Item created", "item": item}


# PUT оновити
@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")

    items[item_id] = item
    return {"message": "Item updated", "item": item}


# DELETE
@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")

    del items[item_id]
    return {"message": "Item deleted"}


# Endpoint для навантажувального тесту
request_count = 0

@app.get("/stress")
def stress():
    global request_count
    request_count += 1

    # Якщо запитів більше певної кількості, сервер починає "лагати"
    if request_count > 20:
        time.sleep(5)  # довга затримка → імітує зависання
    else:
        time.sleep(0.05)

    return {"status": "ok", "requests": request_count}