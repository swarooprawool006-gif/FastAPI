from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# define item model
class item(BaseModel):
    name: str
    price: float

# temporary storage
items ={}

# create
@app.post("/items/")
async def create_item(Item:item):
    item_id = len(items)+1
    items[item_id]=item
    return {"id":item_id,"item": item}

# read
@app.get("/items/{item_id}")
async def read_item(item_id: int):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"id": item_id, "item": items[item_id]}

# update
@app.put("/items/{item_id}")
async def update_item(item_id: int, item: item):
    if item_id in items:
        items[item_id] = item
        return {"message": "Item updated" ,"item":items }
    