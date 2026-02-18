from sqlalchemy.orm import Session
import models

def get_status(db: Session):
    status = db.query(models.HouseStatus).first()
    if not status:
        status = models.HouseStatus(
            electricity=False,
            gate=False,
            windows=False
        )
        db.add(status)
        db.commit()
        db.refresh(status)
    return status

def set_electricity(db: Session, value: bool):
    status = get_status(db)
    status.electricity = value
    db.commit()
    db.refresh(status)
    return status

def set_gate(db: Session, value: bool):
    status = get_status(db)
    status.gate = value
    db.commit()
    db.refresh(status)
    return status

def set_windows(db: Session, value: bool):
    status = get_status(db)
    status.windows = value
    db.commit()
    db.refresh(status)
    return status
