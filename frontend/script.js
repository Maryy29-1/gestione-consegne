const API = "http://localhost:8000";

// Carica ordini
function caricaOrdini() {
  fetch(`${API}/ordini`)
    .then(res => res.json())
    .then(data => {
      const tabella = document.getElementById("tabellaOrdini");
      tabella.innerHTML = "";
      data.forEach(o => {
        tabella.innerHTML += `
          <tr class="border-t">
            <td class="px-4 py-2">${o.codice_spedizione}</td>
            <td class="px-4 py-2">${o.id}</td>
            <td class="px-4 py-2">${o.stato}</td>
            <td class="px-4 py-2">
              <button onclick="rimuoviOrdine('${o.codice_spedizione}')" class="bg-red-500 text-white px-2 py-1 rounded hover:bg-red-600">
                Elimina
              </button>
            </td>
          </tr>`;
      });
    });
}

// Rimuovi ordine
function rimuoviOrdine(codiceSpedizione) {
  fetch(`${API}/ordini/${codiceSpedizione}`, {
    method: "DELETE"
  }).then(() => caricaOrdini());
}

//Messaggio webhook
function mostraMessaggioWebhook(successo, messaggio) {
  const alertBox = document.getElementById("webhookAlert");
  alertBox.textContent = messaggio;
  alertBox.className = `p-4 rounded mb-4 text-white font-semibold ${successo ? "bg-green-500" : "bg-red-500"}`;
  alertBox.classList.remove("hidden");

  // Nasconde il messaggio dopo 4 secondi
  setTimeout(() => {
    alertBox.classList.add("hidden");
  }, 4000);
}

// Invia nuovo ordine
document.addEventListener("DOMContentLoaded", () => {
  caricaOrdini();

  const form = document.getElementById("ordineForm");
  if (form) {
    form.addEventListener("submit", e => {
      e.preventDefault();
      const ordine = {
        indirizzo: document.getElementById("indirizzo").value,
        data_arrivo: document.getElementById("dataArrivo").value,
        priorita: document.getElementById("priorita").value,
        peso: parseFloat(document.getElementById("peso").value),
        volume: parseFloat(document.getElementById("volume").value)
      };
      fetch(`${API}/ordini`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(ordine)
      })
        .then(async res => {
          if (!res.ok) {
            const errore = await res.text();
            throw new Error(errore || "Errore generico");
          }
          const json = await res.json();
          const success = json.webhook_success;
          mostraMessaggioWebhook(success, success
            ? "Ordine registrato e webhook inviato."
            : "Ordine registrato ma webhook fallito.");
          return json;
        })

        .then(() => {
          form.reset();
          caricaOrdini();
        })
        .catch(err => {
          mostraMessaggioWebhook(false, "Errore registrazione ordine o webhook fallito.");
          console.error(err);
        });

    });
  }
});

// CORRIERI

function caricaCorrieri() {
  fetch(`${API}/corrieri`)
    .then(res => res.json())
    .then(data => {
      const tabella = document.getElementById("tabellaCorrieri");
      if (!tabella) return;
      tabella.innerHTML = "";
      data.forEach(c => {
        tabella.innerHTML += `
          <tr class="border-t">
            <td class="px-4 py-2">${c.id}</td>
            <td class="px-4 py-2">${c.codice}</td>
            <td class="px-4 py-2">${c.nome}</td>
            <td class="px-4 py-2">${c.indirizzo}</td>
            <td class="px-4 py-2">
              <button onclick="rimuoviCorriere('${c.codice}')" class="bg-red-500 text-white px-2 py-1 rounded hover:bg-red-600">Elimina</button>
            </td>
          </tr>
        `;
      });
    });
}

function rimuoviCorriere(codice) {
  fetch(`${API}/corrieri/${codice}`, { method: "DELETE" })
    .then(() => caricaCorrieri());
}

document.addEventListener("DOMContentLoaded", () => {
  caricaCorrieri();

  const form = document.getElementById("corriereForm");
  if (form) {
    form.addEventListener("submit", e => {
      e.preventDefault();
      const corriere = {
        nome: document.getElementById("nomeCorriere").value,
        codice: document.getElementById("codiceCorriere").value,
        indirizzo: document.getElementById("indirizzoCorriere").value
      };
      fetch(`${API}/corrieri`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(corriere)
      }).then(() => {
        form.reset();
        caricaCorrieri();
      });
    });
  }
});

// MEZZI

function caricaMezzi() {
  fetch(`${API}/mezzi/`)
    .then(res => res.json())
    .then(data => {
      const tabella = document.getElementById("tabellaMezzi");
      if (!tabella) return;
      tabella.innerHTML = "";
      data.forEach(m => {
        tabella.innerHTML += `
          <tr class="border-t">
            <td class="px-4 py-2">${m.id}</td>
            <td class="px-4 py-2">${m.targa}</td>
            <td class="px-4 py-2">${m.codice}</td>
            <td class="px-4 py-2">${m.capacita_peso} / ${m.capacita_volume}</td>
            <td class="px-4 py-2">${m.corriere_id}</td>
            <td class="px-4 py-2">
              <button onclick="rimuoviMezzo('${m.codice}')" class="bg-red-500 text-white px-2 py-1 rounded hover:bg-red-600">
                Elimina
              </button>
            </td>
          </tr>
        `;
      });
    });
}

function rimuoviMezzo(codice) {
  fetch(`${API}/mezzi/${codice}`, {
    method: "DELETE"
  }).then(() => caricaMezzi());
}

document.addEventListener("DOMContentLoaded", () => {
  caricaMezzi();

  const form = document.getElementById("mezzoForm");
  if (form) {
    form.addEventListener("submit", e => {
      e.preventDefault();
      const mezzo = {
        targa: document.getElementById("targa").value,
        codice: document.getElementById("codiceMezzo").value,
        capacita_peso: parseFloat(document.getElementById("capacitaPeso").value),
        capacita_volume: parseFloat(document.getElementById("capacitaVolume").value),
        corriere_id: parseInt(document.getElementById("corriereId").value)
      };
      fetch(`${API}/mezzi/`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(mezzo)
      }).then(() => {
        form.reset();
        caricaMezzi();
      });
    });
  }
});

// ORDINI PER CORRIERE

function caricaOrdiniCorriere() {
  const codice = document.getElementById("codiceCorriere").value;
  if (!codice) return;

  fetch(`${API}/corrieri/${codice}/ordini`)
    .then(res => res.json())
    .then(data => {
      const tabella = document.getElementById("tabellaOrdiniCorriere");
      tabella.innerHTML = ""; // reset tabella

      data.forEach(o => {
        tabella.innerHTML += `
      <tr class="border-t" data-id="${o.id}">
        <td class="px-4 py-2">${o.id}</td>
        <td class="px-4 py-2">${o.codice_spedizione}</td>
        <td class="px-4 py-2 stato-ordine">${o.stato}</td>
        <td class="px-4 py-2 azioni-ordine">
          ${o.stato !== "completato" ? `
            <button onclick="completaOrdine(${o.id})" class="bg-green-500 text-white px-2 py-1 rounded hover:bg-green-600">
              Contrassegna completato
            </button>` : `<span class="text-green-700 font-semibold">✔</span>`}
        </td>
      </tr>`;
      });
    });
}

function completaOrdine(ordineId) {
  fetch(`${API}/ordini/id/${ordineId}`)
    .then(res => res.json())
    .then(ordine => {
      ordine.stato = "completato"; 
      fetch(`${API}/ordini/id/${ordineId}`, {
        method: "PUT",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(ordine)
      })
        .then(res => res.json())
        .then(updated => {
          const riga = document.querySelector(`tr[data-id="${updated.id}"]`);
          if (riga) {
            riga.querySelector(".stato-ordine").innerHTML = `<span class="text-green-700 font-semibold">Completato ✔</span>`;
            riga.querySelector(".azioni-ordine").innerHTML = `<span class="text-green-500 font-semibold">✔</span>`;
          }
        });
    });
}


//Dettagli ordine

function mostraErrore(msg) {
  const errore = document.getElementById("errore");
  errore.textContent = msg;
  errore.classList.remove("hidden");
  document.getElementById("risultato").classList.add("hidden");
}

function formattaData(iso) {
  return new Date(iso).toLocaleString("it-IT");
}

async function cercaConsegna() {
  const codice = document.getElementById("codiceInput").value;
  if (!codice) return;

  try {
    const resOrdine = await fetch(`${API}/ordini/codice/${codice}`);
    if (!resOrdine.ok) throw new Error("Ordine non trovato");
    const ordine = await resOrdine.json();

    const corriereId = ordine.corriere_id;
    if (!corriereId) throw new Error("Ordine non ancora assegnato a un corriere");

    const resCorrieri = await fetch(`${API}/corrieri`);
    const corrieri = await resCorrieri.json();
    const corriere = corrieri.find(c => c.id === corriereId);
    if (!corriere) throw new Error("Corriere non trovato");

    document.getElementById("indirizzo").textContent = ordine.indirizzo;
    document.getElementById("dataArrivo").textContent = formattaData(ordine.data_arrivo);
    document.getElementById("priorita").textContent = ordine.priorita;
    document.getElementById("consegnaStimata").textContent = formattaData(ordine.data_consegna_stimata);
    document.getElementById("errore").classList.add("hidden");
    document.getElementById("risultato").classList.remove("hidden");

  } catch (err) {
    mostraErrore(err.message);
    console.error(err);
  }
}


