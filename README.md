# Sistema di Gestione Consegne

Sistema web per la gestione automatizzata di consegne, con funzionalità per creare ordini, corrieri, mezzi e assegnare automaticamente spedizioni in base alla distanza e capacità disponibile. Include anche invio webhook e visualizzazione frontend.

## Tecnologie Utilizzate

### Backend
- **Python** - Linguaggio di programmazione 
- **FastAPI** – Framework per API RESTful
- **SQLAlchemy** – ORM per il database
- **PostgreSQL** – Database relazionale
- **geopy** – Geocodifica indirizzi
- **requests** – Invio webhook

### Frontend
- **HTML + Tailwind CSS** – Interfaccia utente responsive
- **JavaScript** – Interazione dinamica

---

## Funzionalità

### Ordini
- Creazione ordine con dati (indirizzo, peso, volume, data, priorità)
- Assegnazione automatica a corriere e mezzo più vicino
- Calcolo automatico della data di consegna stimata
- Stato dell’ordine
- Ricerca per codice o ID
- Visualizzazione in tabella
- Cancellazione

### Corrieri
- Creazione con geocodifica dell’indirizzo (latitudine/longitudine)
- Elenco corrieri con zona
- Visualizzazione ordini per corriere
- Eliminazione

### Mezzi
- Creazione e assegnazione a corriere
- Definizione capacità peso/volume
- Visualizzazione ed eliminazione

### Webhook
- Invio automatico a URL del corriere all’assegnazione ordine
- Messaggio JSON con dettagli della spedizione

---

## Struttura del Progetto

```
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── crud.py
│   └── routers/
│       ├── ordini.py
│       ├── corrieri.py
│       ├── mezzi.py
│       └── webhook.py
├── frontend/
│   ├── index.html
│   ├── ordini.html
│   ├── corrieri.html
│   ├── mezzi.html
│   ├── corrieri_ordini.html
│   ├── consegna.html
│   └── script.js
```

---

## Come Avviare il Progetto

### 1. Requisiti
- Python 3.10+
- PostgreSQL

### 2. Setup Backend

```bash
pip install fastapi sqlalchemy uvicorn geopy requests psycopg2
```

Configura il tuo database PostgreSQL in `database.py`:

```python
SQLALCHEMY_DATABASE_URL = "postgresql://utente:password@localhost:5432/consegne"
```

Avvia il backend:

```bash
python -m uvicorn app.main:app --reload
```

### 3. Frontend

Il frontend è servito automaticamente da FastAPI. Accedi da:
```
http://localhost:8000/
```

---

## Logica di Assegnazione Ordini

1. Quando si crea un ordine, il sistema geocodifica l'indirizzo.
2. Verifica i corrieri più vicini.
3. Per ciascun corriere, controlla i mezzi disponibili (peso/volume).
4. Assegna l'ordine al migliore trovato.
5. Imposta la data stimata di consegna (1-3 giorni in base alla priorità).
6. Invia un webhook al corriere.

---

## Esempio di Webhook Inviato

```json
{
  "codice_spedizione": "123e4567-e89b-12d3-a456-426614174000",
  "corriere": "Mario Rossi",
  "mezzo": "FIAT-01",
  "stato": "assegnato",
  "data_consegna": "2025-06-20T10:00:00",
  "priorita": "media",
  "destinazione": "Via Roma 10, Milano"
}