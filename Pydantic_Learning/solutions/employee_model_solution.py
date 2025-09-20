from pydantic import BaseModel , Field
from typing import Optional
class Employee(BaseModel):
    id:int
    name:str = Field(..., 
                     min_length=3,
                     max_length=50,
                     description="Employe Name",
                     example="Ubaid Kamran"
                     )
    department:Optional[str] = 'Genral'
    salary:float = Field(..., ge=10000)
    
    