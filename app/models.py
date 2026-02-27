from sqlalchemy import Column, Integer, String, Float, DateTime, Enum, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base
import enum

class PrioritaOrdine(enum.Enum):
    alta = "alta"
    media = "media"
    bassa = "bassa"

class StatoOrdine(enum.Enum):
    non_assegnato = "non_assegnato"
    assegnato = "assegnato"
    completato = "completato"


class Ordine(Base):
    __tablename__ = "ordini"

    id = Column(Integer, primary_key=True, index=True)
    indirizzo = Column(String, nullable=False)
    data_arrivo= Column(DateTime)
    priorita = Column(Enum(PrioritaOrdine))
    peso = Column(Float)
    volume = Column(Float)
    codice_spedizione = Column(String, unique=True, index=True)
    stato = Column(Enum(StatoOrdine), default=StatoOrdine.non_assegnato)
    data_consegna_stimata = Column(DateTime)

    corriere_id = Column(Integer, ForeignKey("corrieri.id"))
    mezzo_id = Column(Integer, ForeignKey("mezzi.id"))

class Corriere(Base):
    __tablename__ = "corrieri"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    codice = Column(String, unique=True, index=True)
    indirizzo = Column(String, nullable=False)
    latitudine = Column(Float)
    longitudine = Column(Float)



    webhook_url = Column(String, nullable=True)

    mezzi = relationship("Mezzo", back_populates="corriere")
    ordini = relationship("Ordine")

class Mezzo(Base):
    __tablename__ = "mezzi"

    id = Column(Integer, primary_key=True, index=True)
    targa = Column(String, unique=True)
    codice = Column(String, unique=True)
    capacita_peso = Column(Float)
    capacita_volume = Column(Float)
    corriere_id = Column(Integer, ForeignKey("corrieri.id"))

    corriere = relationship("Corriere", back_populates="mezzi")

