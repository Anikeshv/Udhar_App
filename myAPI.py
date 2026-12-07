from fastapi import FastAPI , Path
from typing import Optional
from pydantic import BaseModel


#python -m uvicorn myAPI:app --reload

customers = [ {
    "customer_id":1234,
    "name":"Sharma Ji",
    "flat":"A302" } ,
    {
    "customer_id":5678,
    "name":"Verma Ji",
    "flat":"A303" }
]

udhars = [{
    "customer_id":1234,
    "amount":120,
    "description":"Milk + Bread" } , 
    {
    "customer_id":5678,
    "amount":160,
    "description":"Milk + fruits" }
]

class Customer(BaseModel):
    customer_id : int
    name : str
    flat : str

class Udhar(BaseModel):
    customer_id : int
    amount : int
    description : str


app = FastAPI()

@app.get("/")
def index():
    return {"Message" : "Welcome"}

@app.get("/get-customer/{customer_id}")
def get_customer(customer_id : int = Path(description="Input the customer id" , gt = 0)):
    for customer in customers:
        if customer["customer_id"] == customer_id:
            return customer

@app.get("/get-udhar/{customer_id}")
def get_udhar(customer_id : int = Path(description="Input the customer id" , gt = 0)):
    for ud in udhars:
            if ud["customer_id"] == customer_id:
                return ud
  
#we can make search by name by taking name from data and searching serially inside it and returning if match found.

@app.post("/create-customer/{customer_id}")
def create_customer(customer_id : int , customer : Customer):
    for customer in customers:
            if customer["customer_id"] == customer_id:
                 return {"Error" : "Customer already exists"}

            customers.append(customer)
            return customers[len(customers)-1]

@app.post("/create-udhar/{customer_id}")
def create_udhar(customer_id : int , ud : Udhar):
        udhars.append(ud)
        return udhars[len(udhars)-1]

