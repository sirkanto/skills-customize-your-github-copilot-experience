from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()


class Item(BaseModel):
    # Add the fields and types for an item
    pass


items = [
    # Add at least three initial items
]


@app.get("/")
def read_root():
    # Return a welcome message
    pass


@app.get("/items")
def read_items():
    # Return all items
    pass


@app.get("/items/{item_id}")
def read_item(item_id: int):
    # Return the matching item or raise HTTPException with status 404
    pass
