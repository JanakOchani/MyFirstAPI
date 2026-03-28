from logging import exception

from fastapi import FastAPI, HTTPException
app = FastAPI()

items = []

@app.get("/")
def root():
    return {"Hello": "World:"}

@app.post("/items")
def create_item(item: str):
    items.append(item)
    print(item)
    return items

@app.get("/items")
def list_items(limit: int=4):
    return items[0:limit]

@app.get("/items/{item_id}")
def get_item(item_id: int) -> str:
    try:
        item = items[item_id]
        print(item)
        return item
    except Exception as error1:
        raise HTTPException(status_code=404, detail="Item not found")

#curl -X POST -H "Content-Type: application/json" 'http://localhost:8000/items?item=peach'
#curl -X GET -H "Content-Type: application/json" 'http://localhost:8000/items?limit2'
#curl -X GET http://127.0.0.1:8000/items/0
