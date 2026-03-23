from fastapi import FastAPI, Depends
from sqlmodel import Session
from .model import Address, Guest, Room, Food, Booking, Staff, Service, parking, payment, Hotel, Salary
from .database import get_session

app = FastAPI()

@app.post("/Address/")
def create_Address(Address : Address, session : Session = Depends(get_session)):
    session.add(Address)
    session.commit()
    session.refresh(Address)
    return Address

@app.post("/Guest/")
def create_Guest(Guest : Guest, session : Session = Depends(get_session)):
    session.add(Guest)
    session.commit()
    session.refresh(Guest)
    return Guest


@app.post("/Room/")
def create_Room(Room : Room, session : Session = Depends(get_session)):
    session.add(Room)
    session.commit()
    session.refresh(Room)
    return Room

@app.post("/Food/")
def create_Food(Food : Food, session : Session = Depends(get_session)):
    session.add(Food)
    session.commit()
    session.refresh(Food)
    return Food


@app.post("/Booking/")
def create_Booking(Booking : Booking, session : Session = Depends(get_session)):
    session.add(Booking)
    session.commit()
    session.refresh(Booking)
    return Booking

@app.post("/Staff/")
def create_Staff(Staff : Staff, session : Session = Depends(get_session)):
    session.add(Staff)
    session.commit()
    session.refresh(Staff)
    return Staff
@app.post("/Service/")
def create_Service(Service : Service, session : Session = Depends(get_session)):
    session.add(Service)
    session.commit()
    session.refresh(Service)
    return Service
@app.post("/parking/")
def create_parking(parking : parking, session : Session = Depends(get_session)):
    session.add(parking)
    session.commit()
    session.refresh(parking)
    return  parking
@app.post("/Hotel/")
def create_Hotel(hotel : Hotel, session : Session = Depends(get_session)):
    session.add(hotel)
    session.commit()
    session.refresh(Hotel)
    return  Hotel
@app.post("/Salary/")
def create_Salary(salary : Salary, session : Session = Depends(get_session)):
    session.add(Salary)
    session.commit()
    session.refresh(Salary)
    return  Salary
@app.post("/payment/")
def create_payment(payment : payment, session : Session = Depends(get_session)):
    session.add(payment)
    session.commit()
    session.refresh(payment)
    return  payment