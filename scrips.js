const host = window.location.hostname;
console.log(host);
const bahnen = [];
let person = document.getElementById("person");
    for (let i = 1; i <= 1000; i++) {
        bahnen.push(0);
        }

function getBahnen() {
    bahnen[person.value] += 1;
    hallo.innerHTML = bahnen;
    person.value = "";

    }



function Moin() {
    hallo.innerHTML = "Moin";

}
