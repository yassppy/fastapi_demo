from typing import Annotated

from fastapi import APIRouter, Query, HTTPException
from sqlmodel import select

from ..db import SessionDep
from ..models import Transaction, TransactionCreate
from typing import List

router = APIRouter(prefix="/transactions", tags=["transactions"])


@router.get("/", response_model=list[Transaction])
async def get_transactions(
    session: SessionDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
):
    return session.exec(
        select(Transaction)
        .offset(offset)
        .limit(limit)
    ).all()

@router.get("/{transaction_id}", response_model=Transaction)
async def get_transaction(
    transaction_id: int,
    session: SessionDep,
):
    transaction = session.get(Transaction, transaction_id)

    if transaction is None:
        raise HTTPException(
            status_code=404,
            detail="Transaction not found",
        )

    return transaction

@router.post("/batch", response_model=list[Transaction])
async def create_transactions(
    transactions: List[TransactionCreate],
    session: SessionDep,
):
    db_transactions = [
        Transaction.model_validate(transaction)
        for transaction in transactions
    ]

    session.add_all(db_transactions)
    session.commit()

    for transaction in db_transactions:
        session.refresh(transaction)

    return db_transactions
