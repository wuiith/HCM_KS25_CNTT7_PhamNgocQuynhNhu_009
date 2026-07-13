from database import Base
from sqlalchemy import Column, Integer, String

class CustomersList(Base):
    __tablename__ = 'customers'

    id = Column(Integer, primary_key=True, autoincrement=True)
    full_name = Column(String(255),nullable=False)
    email = Column(String(255), nullable=False)
    phone_number = Column(String(255), nullable=False)
    customer_type = Column(String(100), nullable=False)