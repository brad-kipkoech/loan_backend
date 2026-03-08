from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base


class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    email = Column(String, unique=True)
    name = Column(String)

    password_hash = Column(String)

    is_admin = Column(Boolean, default=False)

    created_at = Column(DateTime, default=datetime.utcnow)

    payments = relationship("Payment", back_populates="user")


class Payment(Base):

    __tablename__ = "payments"

    id = Column(Integer, primary_key=True)

    user_id = Column(Integer, ForeignKey("users.id"))

    loan_amount = Column(Integer)
    deposit_amount = Column(Integer)

    phone = Column(String)

    status = Column(String, default="PENDING")

    checkout_request_id = Column(String, unique=True)

    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="payments")