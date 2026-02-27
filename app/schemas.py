from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from enum import Enum

class PrioritaOrdine(str, Enum):
    alta = "alta"
    media = "media"
    bassa = "bassa"

class StatoOrdine(str, Enum):
    non_assegnato = "non_assegnato"
    assegnato = "assegnato"
    completato = "completato"

class OrdineBase(BaseModel):
    indirizzo: str
    data_arrivo: datetime
    priorita: PrioritaOrdine
    peso: float
    volume: float
    data_consegna_stimata: Optional[datetime] = None


class OrdineCreate(OrdineBase):
    pass


class OrdineResponse(OrdineBase):
    id: int
    codice_spedizione: str
    stato: StatoOrdine
    corriere_id: Optional[int]
    mezzo_id: Optional[int]
    data_consegna_stimata: Optional[datetime] = None


    model_config = {
    "from_attributes": True
}


class CorriereBase(BaseModel):
    nome: str
    codice: str
    indirizzo: str



class CorriereCreate(CorriereBase):
    pass

class CorriereResponse(CorriereBase):
    id: int
    model_config = {
    "from_attributes": True
}



class MezzoBase(BaseModel):
    targa: str
    codice: str
    capacita_peso: float
    capacita_volume: float
    corriere_id: int

class MezzoCreate(MezzoBase):
    pass
class MezzoResponse(MezzoBase):
    id: int
    
    model_config = {
    "from_attributes": True
}


