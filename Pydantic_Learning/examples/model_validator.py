from pydantic import BaseModel , field_validator , model_validator ,computed_field

class User(BaseModel):
    username:str
    
    @field_validator('username') # before checker
    def username(cls, v):
        if len(v) < 4:
            raise ValueError("username must be 4 charactors")
        return v

class SignupData(BaseModel):
    password:str
    confirm_password:str
    
    @model_validator(mode='after') # after running , after checker
    def password_match(cls, values):
        if values.password != values.confirm_password:
            raise ValueError('password did not match')
        return values
    
class Product(BaseModel):
    price:float
    quantity:int
    
    
    @computed_field # used in just last to compute or examine everything
    @property
    def total_price(self) ->float:
        return self.price * self.quantity