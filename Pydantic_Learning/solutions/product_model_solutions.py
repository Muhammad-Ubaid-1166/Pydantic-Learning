from pydantic import BaseModel

class Product(BaseModel):
    id:int
    name:str
    price:float
    is_stock:bool = True