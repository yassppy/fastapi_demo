from fastapi import APIRouter, HTTPException
from ..models import Customer, CustomerCreate
from ..db import SessionDep

router = APIRouter()

@router.post("/customers", response_model=Customer, tags=["customers"])
async def create_customer(customer_data: CustomerCreate, session: SessionDep):
    db_customer = Customer.model_validate(customer_data)
    session.add(db_customer) # agregar a la sesion
    session.commit() # guardar todos los cambios en la base de datos
    session.refresh(db_customer) # refrescar los datos del cliente para obtener el ID generado
    return db_customer

@router.get("/customers/{customer_id}", response_model=Customer, tags=["customers"])
async def get_customer(customer_id: int, session: SessionDep):
    db_customer = session.get(Customer, customer_id)
    if not db_customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    return db_customer
