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

@router.post("/", response_model=schemas.MezzoResponse)  
def crea_mezzo(mezzo: schemas.MezzoCreate, db: Session = Depends(get_db)):
    return crud.crea_mezzo(db, mezzo)

@router.get("/", response_model=List[schemas.MezzoResponse]) 
def get_mezzi(db: Session = Depends(get_db)):
    return db.query(models.Mezzo).all()

@router.delete("/{codice}") 
def elimina_mezzo(codice: str, db: Session = Depends(get_db)):
    mezzo = db.query(models.Mezzo).filter_by(codice=codice).first()
    if not mezzo:
        raise HTTPException(status_code=404, detail="Mezzo non trovato")
    db.delete(mezzo)
    db.commit()
    return {"msg": "Mezzo eliminato"}
