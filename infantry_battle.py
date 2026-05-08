import random
from dataclasses import dataclass
from enum import Enum
from typing import List

class Faction(Enum):
    """Enum per le fazioni in battaglia"""
    ALPHA = "Fazione Alpha"
    BETA = "Fazione Beta"

@dataclass
class Soldato:
    """Rappresenta un singolo soldato"""
    id: int
    faction: Faction
    health: int = 100
    attack_power: int = 10
    armor: int = 5
    alive: bool = True
    
    def ricevi_danno(self, danno: int):
        """Il soldato riceve danno in base all'armatura"""
        danno_effettivo = max(1, danno - self.armor)
        self.health -= danno_effettivo
        if self.health <= 0:
            self.alive = False
            return f"Soldato {self.id} ({self.faction.value}) è caduto!"
        return f"Soldato {self.id} ({self.faction.value}) ha subito {danno_effettivo} danni (salute: {self.health})"
    
    def attacca(self, avversario: 'Soldato') -> str:
        """Un soldato attacca un avversario"""
        if not self.alive or not avversario.alive:
            return ""
        
        # Calcola il danno con variabilità (±20%)
        danno = self.attack_power + random.randint(-2, 2)
        messaggio = f"Soldato {self.id} ({self.faction.value}) attacca Soldato {avversario.id} "
        messaggio += f"({avversario.faction.value}) per {danno} danni\n"
        messaggio += avversario.ricevi_danno(danno)
        return messaggio

class Formazione:
    """Rappresenta una formazione di fanteria"""
    
    def __init__(self, faction: Faction, numero_soldati: int = 10):
        self.faction = faction
        self.soldati: List[Soldato] = []
        self._crea_soldati(numero_soldati)
    
    def _crea_soldati(self, numero: int):
        """Crea i soldati della formazione"""
        for i in range(numero):
            soldato = Soldato(
                id=i + 1,
                faction=self.faction,
                health=random.randint(80, 120),
                attack_power=random.randint(8, 12),
                armor=random.randint(3, 7)
            )
            self.soldati.append(soldato)
    
    def get_soldati_vivi(self) -> List[Soldato]:
        """Ritorna tutti i soldati ancora vivi"""
        return [s for s in self.soldati if s.alive]
    
    def get_morale(self) -> float:
        """Calcola il morale della formazione (% di soldati vivi)"""
        vivi = len(self.get_soldati_vivi())
        totale = len(self.soldati)
        return (vivi / totale) * 100 if totale > 0 else 0
    
    def attacca_formazione_avversaria(self, avversari: 'Formazione') -> str:
        """La formazione attacca un'altra formazione"""
        attaccanti = self.get_soldati_vivi()
        difensori = avversari.get_soldati_vivi()
        
        if not attaccanti or not difensori:
            return ""
        
        messaggi = []
        # Ogni soldato vivo attacca un nemico casuale
        for attaccante in attaccanti[:len(attaccanti)]:
            difensore = random.choice(difensori)
            messaggio = attaccante.attacca(difensore)
            if messaggio:
                messaggi.append(messaggio)
        
        return "\n".join(messaggi)
    
    def __str__(self) -> str:
        vivi = len(self.get_soldati_vivi())
        totale = len(self.soldati)
        morale = self.get_morale()
        return f"{self.faction.value}: {vivi}/{totale} soldati vivi (Morale: {morale:.1f}%)"

class Battaglia:
    """Gestisce lo scontro tra due formazioni"""
    
    def __init__(self, formazione1: Formazione, formazione2: Formazione, rounds_max: int = 50):
        self.formazione1 = formazione1
        self.formazione2 = formazione2
        self.rounds_max = rounds_max
        self.round_attuale = 0
        self.storia_battaglia = []
    
    def esegui_round(self) -> bool:
        """Esegue un round di battaglia. Ritorna False se la battaglia è finita"""
        self.round_attuale += 1
        
        # Controlla se la battaglia è finita
        if not self.formazione1.get_soldati_vivi() or not self.formazione2.get_soldati_vivi():
            return False
        
        if self.round_attuale > self.rounds_max:
            return False
        
        print(f"\n{'='*80}")
        print(f"ROUND {self.round_attuale}")
        print(f"{'='*80}")
        
        # Formazione1 attacca
        print(f"\n{self.formazione1.faction.value} attacca!")
        attacco1 = self.formazione1.attacca_formazione_avversaria(self.formazione2)
        if attacco1:
            print(attacco1)
            self.storia_battaglia.append(attacco1)
        
        # Formazione2 attacca (se ancora viva)
        if self.formazione2.get_soldati_vivi():
            print(f"\n{self.formazione2.faction.value} contrattacca!")
            attacco2 = self.formazione2.attacca_formazione_avversaria(self.formazione1)
            if attacco2:
                print(attacco2)
                self.storia_battaglia.append(attacco2)
        
        # Status delle formazioni
        print(f"\n--- STATUS DOPO IL ROUND ---")
        print(self.formazione1)
        print(self.formazione2)
        
        return True
    
    def esegui_battaglia(self):
        """Esegue la battaglia fino alla fine"""
        print(f"\n{'*'*80}")
        print(f"INIZIO DELLA BATTAGLIA")
        print(f"{'*'*80}")
        print(self.formazione1)
        print(self.formazione2)
        
        while self.esegui_round():
            pass
        
        self._stampa_risultato()
    
    def _stampa_risultato(self):
        """Stampa il risultato finale della battaglia"""
        print(f"\n{'*'*80}")
        print(f"FINE DELLA BATTAGLIA")
        print(f"{'*'*80}")
        
        vivi1 = len(self.formazione1.get_soldati_vivi())
        vivi2 = len(self.formazione2.get_soldati_vivi())
        
        print(f"\nRisultato finale dopo {self.round_attuale} round:")
        print(self.formazione1)
        print(self.formazione2)
        
        if vivi1 > vivi2:
            print(f"\n🏆 VITTORIA: {self.formazione1.faction.value}!")
        elif vivi2 > vivi1:
            print(f"\n🏆 VITTORIA: {self.formazione2.faction.value}!")
        else:
            print(f"\n⚔️ PAREGGIO: Entrambe le formazioni sono distrutte!")

def main():
    """Funzione principale per eseguire la simulazione"""
    print("\n" + "="*80)
    print("SIMULATORE DI BATTAGLIA TRA FORMAZIONI DI FANTERIA")
    print("="*80 + "\n")
    
    # Crea le due formazioni
    formazione_alpha = Formazione(Faction.ALPHA, numero_soldati=15)
    formazione_beta = Formazione(Faction.BETA, numero_soldati=12)
    
    # Crea e esegui la battaglia
    battaglia = Battaglia(formazione_alpha, formazione_beta, rounds_max=50)
    battaglia.esegui_battaglia()

if __name__ == "__main__":
    main()
