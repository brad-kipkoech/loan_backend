from pydantic import BaseModel


class STKPushRequest(BaseModel):

    phone: str
    loan_amount: int


class PaymentStatus(BaseModel):

    status: str