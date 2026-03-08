from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from database import get_db
from models import Payment, User
from services.security import get_current_user

router = APIRouter(prefix="/api/admin", tags=["admin"])


@router.get("/payments")
async def get_payments(
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):

    if not user.is_admin:
        raise HTTPException(403, "Not authorized")

    result = await db.execute(select(Payment))
    payments = result.scalars().all()

    return payments