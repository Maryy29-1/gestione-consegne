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
        
#creazione corriere
@router.post("/corrieri")
def crea_corriere(corriere: schemas.CorriereCreate, db: Session = Depends(get_db)):
    return crud.crea_corriere(db, corriere)

@router.get("/corrieri", response_model=List[schemas.CorriereResponse])
def get_corrieri(db: Session = Depends(get_db)):
    return db.query(models.Corriere).all()

#elimanzione corriere
@router.delete("/corrieri/{codice}")
def elimina_corriere(codice: str, db: Session = Depends(get_db)):
    corriere = db.query(models.Corriere).filter_by(codice=codice).first()
    if not corriere:
        raise HTTPException(status_code=404, detail="Corriere non trovato")
    db.delete(corriere)
    db.commit()
    return {"msg": "Corriere eliminato"}

@router.get("/corrieri/{codice}/ordini", response_model=List[schemas.OrdineResponse])
def get_ordini_corriere(codice: str, db: Session = Depends(get_db)):
    corriere = db.query(models.Corriere).filter_by(codice=codice).first()
    if not corriere:
        raise HTTPException(status_code=404, detail="Corriere non trovato")
    return corriere.ordini

