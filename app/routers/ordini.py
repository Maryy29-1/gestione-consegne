from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from .. import crud, schemas, models
from ..database import SessionLocal

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/ordini")
def crea_ordine(ordine: schemas.OrdineCreate, db: Session = Depends(get_db)):
    ordine_creato = crud.crea_ordine(db, ordine)
    return {
        "ordine": schemas.OrdineResponse.from_orm(ordine_creato),
        "webhook_success": getattr(ordine_creato, "_webhook_success", True)
    }


@router.get("/ordini", response_model=List[schemas.OrdineResponse])
def get_ordini(db: Session = Depends(get_db)):
    return db.query(models.Ordine).order_by(models.Ordine.priorita.asc()).all()

@router.get("/ordini/codice/{codice_spedizione}", response_model=schemas.OrdineResponse)
def get_stato_ordine(codice_spedizione: str, db: Session = Depends(get_db)):
    ordine = db.query(models.Ordine).filter_by(codice_spedizione=codice_spedizione).first()
    if not ordine:
        raise HTTPException(status_code=404, detail="Ordine non trovato")
    return ordine

@router.get("/ordini/id/{ordine_id}", response_model=schemas.OrdineResponse)
def get_ordine_by_id(ordine_id: int, db: Session = Depends(get_db)):
    ordine = db.query(models.Ordine).filter(models.Ordine.id == ordine_id).first()
    if ordine is None:
        raise HTTPException(status_code=404, detail="Ordine non trovato")
    return ordine

@router.delete("/ordini/{codice_spedizione}")
def elimina_ordine(codice_spedizione: str, db: Session = Depends(get_db)):
    ordine = db.query(models.Ordine).filter_by(codice_spedizione=codice_spedizione).first()
    if not ordine:
        raise HTTPException(status_code=404, detail="Ordine non trovato")
    db.delete(ordine)
    db.commit()
    return {"msg": "Ordine eliminato"}

@router.put("/ordini/id/{ordine_id}", response_model=schemas.OrdineResponse)
def aggiorna_ordine(ordine_id: int, ordine_data: schemas.OrdineCreate, db: Session = Depends(get_db)):
    ordine = db.query(models.Ordine).filter_by(id=ordine_id).first()
    if not ordine:
        raise HTTPException(status_code=404, detail="Ordine non trovato")
    for key, value in ordine_data.dict().items():
        setattr(ordine, key, value)
    db.commit()
    db.refresh(ordine)
    return ordine

