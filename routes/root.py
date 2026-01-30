from fastapi import APIRouter
from pydantic import BaseModel
import json

router = APIRouter()

class Item(BaseModel):
    name : str


@router.get("/")
def root():
    return "testing"



@router.post("/")
def write(data : Item):
    try:
        with open("file.json","w") as f:
            f.write(json.dumps({"name":data.name}))
        return "success"
    except Exception as err:
        return err