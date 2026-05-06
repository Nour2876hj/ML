let dateActuelle = new Date();
let moisCourant = dateActuelle.getMonth();
let anneeCourante = dateActuelle.getFullYear();

const moisFrancais = [
    'Janvier', 'Février', 'Mars', 'Avril', 'Mai', 'Juin',
    'Juillet', 'Août', 'Septembre', 'Octobre', 'Novembre', 'Décembre'
];

const joursFrancais = [
    'Lundi', 'Mardi', 'Mercredi', 'Jeudi', 'Vendredi', 'Samedi', 'Dimanche'
];

function formaterDate(date) {
    const jour = date.getDate();
    const mois = moisFrancais[date.getMonth()];
    const annee = date.getFullYear();
    const jourSemaine = joursFrancais[date.getDay() === 0 ? 6 : date.getDay() - 1];
    return `${jourSemaine} ${jour} ${mois} ${annee}`;
}

function afficherCalendrier() {
    const premierJourMois = new Date(anneeCourante, moisCourant, 1);
    const dernierJourMois = new Date(anneeCourante, moisCourant + 1, 0);
    const dernierJourMoisPrecedent = new Date(anneeCourante, moisCourant, 0);
    
    let premierJourSemaine = premierJourMois.getDay();
    premierJourSemaine = premierJourSemaine === 0 ? 6 : premierJourSemaine - 1;
    
    const joursDansMois = dernierJourMois.getDate();
    const joursDansMoisPrecedent = dernierJourMoisPrecedent.getDate();
    
    let calendrierHTML = '';
    
    // Jours du mois précédent
    for (let i = premierJourSemaine; i > 0; i--) {
        const jour = joursDansMoisPrecedent - i + 1;
        calendrierHTML += `<td class="jour jour-autre-mois">${jour}</td>`;
    }
    
    // Jours du mois courant
    for (let i = 1; i <= joursDansMois; i++) {
        const estAujourdhui = 
            i === dateActuelle.getDate() && 
            moisCourant === dateActuelle.getMonth() && 
            anneeCourante === dateActuelle.getFullYear();
        
        const classeJour = estAujourdhui ? 'jour jour-actuel' : 'jour';
        calendrierHTML += `<td class="${classeJour}" onclick="selectionnerJour(${i})">${i}</td>`;
    }
    
    // Jours du mois suivant
    const joursTotal = premierJourSemaine + joursDansMois;
    const joursRestants = Math.ceil(joursTotal / 7) * 7 - joursTotal;
    
    for (let i = 1; i <= joursRestants; i++) {
        calendrierHTML += `<td class="jour jour-autre-mois">${i}</td>`;
    }
    
    document.getElementById('calendrierJours').innerHTML = calendrierHTML;
    document.getElementById('moisAnnee').textContent = `${moisFrancais[moisCourant]} ${anneeCourante}`;
    
    const aujourdhui = new Date();
    document.getElementById('dateActuelle').textContent = formaterDate(aujourdhui);
}

function moisPrecedent() {
    moisCourant--;
    if (moisCourant < 0) {
        moisCourant = 11;
        anneeCourante--;
    }
    afficherCalendrier();
}

function moisSuivant() {
    moisCourant++;
    if (moisCourant > 11) {
        moisCourant = 0;
        anneeCourante++;
    }
    afficherCalendrier();
}






// Afficher le calendrier au chargement
document.addEventListener('DOMContentLoaded', afficherCalendrier);