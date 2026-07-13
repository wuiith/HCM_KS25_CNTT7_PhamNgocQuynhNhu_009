from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from services import *
from schemas import InputCustomer

app = FastAPI(title='CUSTOMERS')

Base.metadata.create_all(bind=engine)

#3
@app.get('/customers/search', tags=['Customers'])
def search_cus_by_type(customer_type: str,db: Session = Depends(get_db)):
    return search_customer(customer_type, db)

#7
@app.delete('/customers/{customer_id}', tags=['Customers'])
def delete_customer_by_id(customer_id: int, db: Session = Depends(get_db)):
    return delete_customer(customer_id, db)

#1
@app.get('/', tags=['Customers'])
def test(db: Session = Depends(get_db)):
    return test_server(db)

#2
@app.get('/customers', tags=['Customers'])
def get_all_customers(db: Session = Depends(get_db)):
    return get_customer(db)

#4
@app.get('/customers/{customer_id}', tags=['Customers'])
def get_customer_by_id(customer_id: int, db: Session = Depends(get_db)):
    return get_cus_detail(customer_id, db)

#5
@app.post('/customers', tags=['Customers'])
def add_new_cus(user: InputCustomer ,db: Session = Depends(get_db)):
    return add_customer(user, db)

#6
@app.put('/customers/{customer_id}', tags=['Customers'])
def update_information(customer_id: int, user: InputCustomer, db: Session = Depends(get_db)):
    return update_cus(customer_id, user, db)



