from fastapi import FastAPI
import json
from routes import root, user
from utils.database import Base,engine

Base.metadata.create_all(bind=engine)


app = FastAPI()

arr = [2,3,4,5,65,6]


app.include_router(root.router)
app.include_router(user.router)


@app.get("/items/{idx}")
def read(idx):
    try:
        return {f"item {idx}": arr[int(idx)] }
    except Exception as err:
        return "No item with this index"
    
@app.post("/add")
def addItem(item):
    try: 
        arr.append(int(item))
        return arr
    except Exception as err:
        return f"invalid item: {err} "

@app.delete("/delete/{idx}")
def remove(idx):
    try:
        arr.pop(int(idx))
        return arr
    except Exception as err:
        return f"Failed: {err}"
    

@app.patch("/update/{idx}")
def update(idx, q):
    try:
        arr[int(idx)] = int(q)
        return arr
    except Exception as err:
        return f"Failed: {err}"