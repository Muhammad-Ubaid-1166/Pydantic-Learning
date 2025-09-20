# 1 model jo kisi or model ko refference kar raha ho 
# 1 model jo khud ko refference kar raha ho

from typing import List , Optional
from pydantic import BaseModel

class Address(BaseModel):
    street:str
    city:str
    postal_code:str
    
class User(BaseModel):
    id:int
    name:str
    address:Address # nested model refferencing  , ye wali class(user) , class(Address) ko refference kar rahi he

class Comment(BaseModel):
    id:int
    content:str
    replies:Optional[list['Comment']] = None # it is a self refference like Comment refference itself , jo nested comments ho ge wo class(comments) ki tarah he treat ho ge

Comment.model_rebuild()

address = Address(
    street="123 something",
    city="karachi",
    postal_code="1001A"
)

user = User(
    id=1,
    name="ubaid",
    address=address
)

comment = Comment(
    id=1,
    content="first comment",
    replies=[
        Comment(id=2 , content="reply1")
        Comment(id=3 , content="reply2")
    ]
)
