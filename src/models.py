from datetime import UTC, datetime

from pydantic import computed_field
from sqlmodel import SQLModel, Field

# ============ MODELOS PARA BASE DE DATOS ============

class CustomerBase(SQLModel):
    name: str
    description: str | None = None
    email: str
    age: str | None = None


class Customer(CustomerBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(UTC)
    )


class CustomerCreate(CustomerBase):
    pass


class TransactionBase(SQLModel):
    invoice_id: int
    amount: float
    description: str


class Transaction(TransactionBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(UTC)
    )


class TransactionCreate(TransactionBase):
    pass


# class Invoice(SQLModel, table=True):
#     id: int | None = Field(default=None, primary_key=True)
#     customer_id: int = Field(foreign_key="customer.id")
#     total: int
#     created_at: datetime = Field(
#         default_factory=lambda: datetime.now(UTC)
#     )


# # ============ MODELOS PARA RESPUESTAS ============

# class TransactionRead(SQLModel):
#     id: int
#     amount: float
#     description: str


# class InvoiceRead(SQLModel):
#     id: int
#     customer_id: int
#     total: int

#     transactions: list[TransactionRead] = Field(default_factory=list)

#     @computed_field
#     @property
#     def amount_total(self) -> float:
#         return sum(transaction.amount for transaction in self.transactions)
