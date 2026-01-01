from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

class Item(BaseModel):
    name:str
    description:str |None=None
    price:float
    tax:float |None=None
    
@app.get("/")
def read_root():
    return {"message":"welcome to FastAPI"}

@app.get("/items/{item_id}")
def read_item(item_id:int,q:str|None=None):
    return{"item_id":item_id,"query":q}


@app.post("/items")
def create_item(item:Item):
    total_price=item.price + (item.tax if item.tax else 0)
    return {
        "name":item.name,
        "description":item.description,
        "total_price":total_price
    }