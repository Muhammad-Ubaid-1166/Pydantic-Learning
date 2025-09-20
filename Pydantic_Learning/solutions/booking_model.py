from pydantic import BaseModel , Field , computed_field

class Booking(BaseModel):
    user_id:int = Field(...)
    room_id:int = Field(...)
    nights: int = Field(...,gt=1)
    rate_per_night:float
    
    @computed_field
    @property
    def total_collector(self) ->float:
        total_amount = self.nights * self.rate_per_night