from fastapi import APIRouter, Depends, HTTPException, Request

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from database import get_db
from models import Payment, User

from schemas.payment import STKRequest
from services.security import get_current_user
from services.mpesa_service import get_token, generate_password

router = APIRouter(prefix="/api/mpesa", tags=["mpesa"])


LOAN_OPTIONS = [10000, 20000, 50000, 100000, 150000]


@router.post("/stkpush")
async def stk_push(
    data: STKRequest,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):

    if data.loan_amount not in LOAN_OPTIONS:
        raise HTTPException(400, "Invalid loan amount")

    deposit = round(data.loan_amount * 0.05)

    password, timestamp = generate_password()

    token = await get_token()

    payment = Payment(
        user_id=user.id,
        loan_amount=data.loan_amount,
        deposit_amount=deposit,
        phone=data.phone
    )

    db.add(payment)
    await db.commit()
    await db.refresh(payment)

    return {
        "deposit_amount": deposit
    }