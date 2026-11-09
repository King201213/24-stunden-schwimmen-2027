
const host = window.location.hostname;
console.log(host);
const bahnen = [];
if (host === "localhost" && !window.location.pathname.endsWith("/admin.html")) {
    window.location.replace("admin.html");



}


let person = document.getElementById("person");
    for (let i = 1; i <= 1000; i++) {
        bahnen.push(0);
        }

        async function zeigeBahnen() {
    const nr = person.value;
    const ergebnis = document.getElementById("ergebnis");
    
    person.value = "";

    const res = await fetch("/api/abfrage", {      
        method: "POST",                           
        headers: { "Content-Type": "application/json" },    
        body: JSON.stringify({ person: Number(nr) })
    });
    const antwort = await res.json();
    if (res.ok) {
        ergebnis.innerHTML = antwort.name +" hat startnummer:"+ nr + " hat " + antwort.bahnen + " Bahnen geschwommen.";
        setTimeout(() => {
            ergebnis.innerHTML = "";
        }, 15000);
    } else {
        ergebnis.innerHTML = "Fehler: " + antwort.fehler;
    }
}

function getBahnen() {
    bahnen[person.value - 1] += 1;
    console.log(bahnen);
    person.value = "";

    }

async function sendBahnen() {

    const res = await fetch("/api/daten",{
        method:"post",
        headers:{"Content-Type": "application/json"},
        body: JSON.stringify({bahnen: bahnen})
});
bahnen.fill(0);
const antwort = await res.json();
console.log(antwort);



}


function taste(ziffer) {
    person.value += ziffer;
}

function löschen() {
    person.value = "";
}
