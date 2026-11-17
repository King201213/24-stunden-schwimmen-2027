const host = window.location.hostname; // Hostname des aktuellen Browsers, damit erkannt wird, ob die Seite lokal läuft.
console.log(host); // Ausgabe des Hosts zur Fehlersuche im Browser.

const bahnen = []; // Array für alle möglichen Personeneinträge; darin stehen die gezählten Bahnen.
if (host === "localhost" && !window.location.pathname.endsWith("/admin.html")) {
    window.location.replace("admin.html");
}

let person = document.getElementById("person"); // Referenz auf das Eingabefeld für die Startnummer.
for (let i = 1; i <= 1000; i++) { // Initialisiert das Array mit 0 Bahnen für alle möglichen Einträge.
    bahnen.push(0);
}

async function zeige_Bahnen() { // Ruft die Daten einer Person vom Server ab und zeigt sie an.
    const nr = person.value; // Aktuell eingegebene Personennummer.
    const ergebnis = document.getElementById("ergebnis"); // Bereich für Meldungen und Anzeigen.

    person.value = ""; // Eingabe nach der Abfrage sofort löschen.

    const res = await fetch("/api/abfrage", { // Sendet die Personennummer an den Server.      
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ person: Number(nr) })
    });
    const antwort = await res.json(); // Liest die JSON-Antwort des Servers.
    if (res.ok) { // Prüft, ob die Anfrage erfolgreich war.
        ergebnis.innerHTML = antwort.name + " hat Startnummer: " + nr + " hat " + antwort.bahnen + " Bahnen geschwommen."; // Zeigt die Antwort auf der Seite an.
        setTimeout(() => {
            ergebnis.innerHTML = ""; // Blendet die Meldung nach 15 Sekunden wieder aus.
        }, 15000);
    } else {
        ergebnis.innerHTML = "Fehler: " + antwort.fehler; // Zeigt eine Fehlermeldung an.
    }
}

function getBahnen() { // Zählt eine Bahn für die aktuell eingegebene Person.
    bahnen[person.value - 1] += 1; // Erhöht den Eintrag für die gewählte Person.
    console.log(bahnen); // Gibt das Array zur Kontrolle in der Konsole aus.
    person.value = ""; // Leert das Eingabefeld nach der Eingabe.
}
async function getBahnen_admin() {
    const startnummer = Number(document.getElementById("person_admin").value);
    const anzahl = Number(document.getElementById("bahnenhinzufügen").value);

    if (!Number.isInteger(startnummer) || startnummer < 1 || startnummer > 999 ||
        !Number.isInteger(anzahl) || anzahl < 1) {
        return;
    }

    bahnen[startnummer - 1] += anzahl;
    await sendBahnen();
    document.getElementById("person_admin").value = "";
    document.getElementById("bahnenhinzufügen").value = "";
}






async function sendBahnen() { // Sendet die gezahlten Bahnen an den Server.
    const res = await fetch("/api/daten", { // POST-Anfrage an den Server für die Datenspeicherung.
        method: "post",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ bahnen: bahnen })
    });
    bahnen.fill(0); // Setzt das Array nach dem Senden zurück.
    const antwort = await res.json(); // Liest die Serverantwort.
    console.log(antwort); // Ausgabe der Rückmeldung zur Kontrolle.
}

function taste(ziffer) { // Fügt eine Ziffer zur aktuellen Eingabe hinzu.
    person.value += ziffer;
}

function löschen() { // Leert das Eingabefeld.
    person.value = "";
}

async function neue_person(){
    const neueperson = document.getElementById("neueperson");
    const neuegruppe = document.getElementById("neuegruppe");
    const anzeige = document.getElementById("neue_person_zeigen");
    const res = await fetch("/api/neue_person", { // POST-Anfrage an den Server für die Datenspeicherung.
        method: "post",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({name:neueperson.value,gruppe:neuegruppe.value})
    });
    const antwort = await res.json();
        if (res.ok) {                       // Statuscode 200-299
        anzeige.innerHTML = antwort.name + " hat Startnummer " + antwort.nummer;
        neueperson.value = "";          // Felder leeren
        neuegruppe.value = "";
    } else {                            // 400 oder 409 vom Server
        anzeige.innerHTML = "Fehler: " + antwort.fehler;
    }

    
}


async function Personen_entfernen(){
    const nr = entfernen.value; // Aktuell eingegebene Personennummer.
    const ergebnis = document.getElementById("person_entfernt"); // Bereich für Meldungen und Anzeigen.

    entfernen.value = ""; // Eingabe nach der Abfrage sofort löschen.

    const res = await fetch("/api/person_entfernen", { // Sendet die Personennummer an den Server.      
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ person: Number(nr) })
    });
    const antwort = await res.json(); // Liest die JSON-Antwort des Servers.
    if (res.ok) { // Prüft, ob die Anfrage erfolgreich war.
        ergebnis.innerHTML = antwort.name + " hat Startnummer: " + nr + " hat " + antwort.bahnen + " Bahnen geschwommen."; // Zeigt die Antwort auf der Seite an.
        setTimeout(() => {
            ergebnis.innerHTML = ""; // Blendet die Meldung nach 15 Sekunden wieder aus.
        }, 15000);
    } else {
        ergebnis.innerHTML = "Fehler: " + antwort.fehler; // Zeigt eine Fehlermeldung an.
    }







}