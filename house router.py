from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
from house_service import set_electricity, set_gate, set_windows

router = APIRouter(tags=["House"])

# Database dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Electricity routes
@router.post("/electricity/on")
def electricity_on(db: Session = Depends(get_db)):
    return set_electricity(db, True)

@router.post("/electricity/off")
def electricity_off(db: Session = Depends(get_db)):
    return set_electricity(db, False)

# Gate routes
@router.post("/gate/open")
def gate_open(db: Session = Depends(get_db)):
    return set_gate(db, True)

@router.post("/gate/close")
def gate_close(db: Session = Depends(get_db)):
    return set_gate(db, False)

# Windows routes
@router.post("/windows/open")
def windows_open(db: Session = Depends(get_db)):
    return set_windows(db, True)

@router.post("/windows/close")
def windows_close(db: Session = Depends(get_db)):
    return set_windows(db, False)
