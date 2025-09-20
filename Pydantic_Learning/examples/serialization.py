from pydantic import BaseModel, ConfigDict
from typing import List
from datetime import datetime

class Address(BaseModel):
    street: str
    city: str
    zip_code: str

class User(BaseModel):
    id: int
    name: str
    email: str
    is_active: bool = True
    createdAt: datetime
    address: Address
    tags: List[str] = []

    model_config = ConfigDict(
        json_encoders={datetime:lambda v: v.strftime
                       ('%d-%m-%Y %H:%M:S')}
    )

# Create a user instance
user = User(
    id=1,
    name="ubaid",
    email="ubaid@gmail.com",
    createdAt=datetime(2025, 3, 15, 14, 30),
    address=Address( 
        street="somewhere",
        city="karachi",
        zip_code="00323",
    ),
    is_active=True,  # Comma added here
    tags=["premium", "subscriber"]  # Fixed: use =, not :, and no extra =
)

# 2024 = Year = The year 2024
# 3	Month = March (3rd month)
# 15 = Day = The 15th day of the month
# 14 = Hour = 2 PM in 24-hour format (14)
# 30 = Minute = 30 minutes past the hour

# using model_dump() -dict

python_dict = user.model_dump()
print(python_dict)

print()

# using model_dump_json()
print()

json_str = user.model_dump_json()
print(json_str)
