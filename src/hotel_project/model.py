from pydantic import BaseModel
from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime, date


class Address(SQLModel, table = True):
    id : int | None  = Field(default = None, primary_key = True)
    city : str  | None  = Field(default = None)
    state : str  | None  = Field(default = None)
    country : str  | None  = Field(default = None)
    pincode : str  | None  = Field(default = None)
    latitude : float | None = Field(default  = None)
    longitude : float |  None = Field(default = None)

    
class Hotel(SQLModel, table = True):
      id : int | None  = Field(default = None, primary_key = True)
      address_id  : int | None = Field(default = None, foreign_key = "address.id")
      address : int | None = Relationship()
      email : str | None = Field(index = True,  unique = True)
      phone : str | None = Field(default = None)


class Guest(SQLModel, table = True):
    id : int | None  = Field(default = None, primary_key = True)
    name : str  | None  = Field(default = None)
    email : str  | None  = Field(default = None)
    address_id  : int | None = Field(default = None, foreign_key = "address.id")
    address : Address | None = Relationship()
    id_proof : str  | None  = Field(default = None)
    id_number : int  | None  = Field(default = None)


class Room(SQLModel, table = True):
    id : int | None  = Field(default = None, primary_key = True)
    number : int  | None  = Field(default = None)
    type :  str  | None  = Field(default = None)
    total_bed : int | None  = Field(default = None)
    available_bed : int | None = Field(default = None)
    price_Per_Night : int | None  = Field(default = None)
    status : str | None  = Field(default = None)


class Food(SQLModel, table  = True):
     id : int | None  = Field(default = None, primary_key = True)
     name : str | None  = Field(default  = True)
     type :  str | None  = Field(default  = True)


class Booking(SQLModel, table = True):
    id : int | None  = Field(default = None, primary_key = True)
    guest_id : int  | None = Field(default = None, foreign_key = "guest.id")
    guest : Guest | None = Relationship()
    room_id : int | None = Field(default = None, foreign_key = "room.id")
    room : Room | None = Relationship()
    incoming_date : date | None = Field(default  = None)
    outging_date : date | None = Field(default  = None)
    total_Amount : str | None = Field(default  = None)
    booking_Date : date | None = Field(default  = None)
    


class Staff(SQLModel, table  = True):
     id : int | None  = Field(default = None, primary_key = True)
     name : str  | None  = Field(default = None)
     phone : int | None = Field(default = None)
     email : str  | None  = Field(default = None)
     role : str | None  = Field(default  = None)
     address_id  : int | None = Field(default = None, foreign_key = "address.id")
     address : Address | None = Relationship()
     date_joining : date | None  = Field(default  =  None)

class Salary(SQLModel, table = True):
     id : int | None  = Field(default = None, primary_key = True)
     staff_id : int | None = Field(default = None, foreign_key = "staff.id")
     staff : Staff | None = Relationship()

class Service(SQLModel, table  = True):
     id : int | None  = Field(default = None, primary_key = True)
     food_id : int | None = Field(default = None, foreign_key = "food.id")
     food : Food | None = Relationship()
     name : str  | None  = Field(default = None)
     description : str  | None  = Field(default = None)
     price : int | None = Field(default = None)


class parking(SQLModel, table  = True):
     id : int | None  = Field(default = None, primary_key = True)
     name : str | None = Field(default  =  None)
     address_id  : int | None = Field(default = None, foreign_key = "address.id")
     address : Address | None = Relationship()
     hotel_id  : int | None = Field(default = None, foreign_key = "hotel.id")
     hotel : Hotel | None =  Relationship()


class payment(SQLModel, table = True):
     id : int | None  = Field(default = None, primary_key = True)
     refrence_id : int | None = Field(default  = None)
     name : str  | None  = Field(default = None)
     booking_id : int | None = Field(default = None, foreign_key = "booking.id")
     booking : Booking | None  = Relationship()
     amount : int | None = Field(default  = None)
     payment_Date : date | None = Field(default  = None)
     payment_Method : str | None = Field(default = None)
     status :  str | None = Field(default = None)



