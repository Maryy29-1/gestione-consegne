from sqlalchemy.orm import Session
from . import models, schemas
from uuid import uuid4
import requests 

from geopy.geocoders import Nominatim
from geopy.distance import geodesic
from datetime import datetime, timedelta


def crea_ordine(db: Session, ordine: schemas.OrdineCreate):
    codice_spedizione = str(uuid4())
    db_ordine = models.Ordine(**ordine.dict(),codice_spedizione=codice_spedizione,
                              stato=models.StatoOrdine.non_assegnato)

    db.add(db_ordine)
    db.commit()
    db.refresh(db_ordine)

    assegnato = assegna_ordine_automaticamente(db, db_ordine)
    if assegnato:
        db_ordine.stato = models.StatoOrdine.assegnato
        db.commit()
        db.refresh(db_ordine)
        return db_ordine

    return assegnato or db_ordine




def crea_corriere(db: Session, corriere: schemas.CorriereCreate):
    webhook_default = "http://localhost:8000/webhook/corriere"

    coords = geocodifica_indirizzo(corriere.indirizzo)
    if coords is None:
        raise ValueError("Indirizzo non valido")

    latitudine, longitudine = coords
    data = corriere.dict()
    data["webhook_url"] = webhook_default
    data["latitudine"] = latitudine
    data["longitudine"] = longitudine

    db_corriere = models.Corriere(**data)
    db.add(db_corriere)
    db.commit()
    db.refresh(db_corriere)

    ordini_non_assegnati = db.query(models.Ordine).filter(
        models.Ordine.stato == models.StatoOrdine.non_assegnato
    ).all()

    for ordine in ordini_non_assegnati:
        assegnato = assegna_ordine_automaticamente(db, ordine)
        if assegnato:
            ordine.stato = models.StatoOrdine.assegnato
            db.commit()
            db.refresh(ordine)

    return db_corriere





def crea_mezzo(db: Session, mezzo: schemas.MezzoCreate):
    db_mezzo = models.Mezzo(**mezzo.dict())
    db.add(db_mezzo)
    db.commit()
    db.refresh(db_mezzo)
    return db_mezzo

geolocator = Nominatim(user_agent="consegne_app")

def geocodifica_indirizzo(indirizzo: str):
    location = geolocator.geocode(indirizzo)
    if location:
        return (location.latitude, location.longitude)
    return None

def assegna_ordine_automaticamente(db: Session, ordine: models.Ordine):
    posizione_consegna = geocodifica_indirizzo(ordine.indirizzo)
    if not posizione_consegna:
        return None  

    migliori_corrieri = []

    for corriere in db.query(models.Corriere).all():
        posizione_corriere = (corriere.latitudine, corriere.longitudine)
        distanza = geodesic(posizione_consegna, posizione_corriere).kilometers

        for mezzo in corriere.mezzi:
            peso_usato = sum(o.peso for o in db.query(models.Ordine).filter_by(mezzo_id=mezzo.id).all())
            volume_usato = sum(o.volume for o in db.query(models.Ordine).filter_by(mezzo_id=mezzo.id).all())

            if (peso_usato + ordine.peso <= mezzo.capacita_peso and
                volume_usato + ordine.volume <= mezzo.capacita_volume):
                migliori_corrieri.append((distanza, corriere, mezzo))

    if not migliori_corrieri:
        return None

    migliori_corrieri.sort(key=lambda x: x[0])  # più vicino

    distanza, corriere_scelto, mezzo_scelto = migliori_corrieri[0]
    ordine.corriere_id = corriere_scelto.id 
    ordine.mezzo_id = mezzo_scelto.id

    # imposta la data stimata di arrivo
    if ordine.priorita == models.PrioritaOrdine.alta:
        max_giorni = 1
    elif ordine.priorita == models.PrioritaOrdine.media:
        max_giorni = 2
    else:
        max_giorni = 3

    ordine.data_consegna_stimata = ordine.data_arrivo + timedelta(days=max_giorni)
    db.commit()
    db.refresh(ordine)
    # Invio webhook al corriere
    if corriere_scelto.webhook_url:
        payload = {
            "codice_spedizione": ordine.codice_spedizione,
            "corriere": corriere_scelto.nome,
            "mezzo": mezzo_scelto.codice,
            "stato": ordine.stato.value,
            "data_consegna": ordine.data_arrivo.isoformat(),
            "priorita": ordine.priorita.value,
            "destinazione": ordine.indirizzo
        }
        try:
            requests.post(corriere_scelto.webhook_url, json=payload, timeout=3)
        except Exception as e:
            print(f"Errore invio webhook: {e}")

    return ordine