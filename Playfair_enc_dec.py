def pripremi_tekst(tekst, za_sifrovanje=True):
    # Standardna zamena slova 'j' sa 'i' i čišćenje teksta
    tekst = tekst.lower().replace(" ", "").replace("j", "i") 
    pročišćen = ""
    i = 0
    
    if za_sifrovanje:
        # Linearni prolaz kroz tekst za rešavanje duplih slova u paru
        while i < len(tekst):
            a = tekst[i]
            if i + 1 == len(tekst):
                pročišćen += a + 'x'
                i += 1
            else:
                b = tekst[i + 1]
                if a == b:
                    pročišćen += a + 'x'
                    i += 1
                else:
                    pročišćen += a + b
                    i += 2
        return pročišćen
    return tekst

def kreiraj_matricu(kljuc):
    abeceda = "abcdefghiklmnopqrstuvwxyz" # Bez 'j'
    kljuc = kljuc.lower().replace(" ", "").replace("j", "i")
    
    puna_lista = []
    # Prvo dodajemo slova ključa, pa ostatak abecede bez duplikata
    for char in kljuc + abeceda:
        if char not in puna_lista:
            puna_lista.append(char)
            
    # List Comprehension za pravljenje 5x5 matrice
    return [puna_lista[i:i+5] for i in range(0, 25, 5)]

def prikazi_matricu(matrica):
    print("\n--- Playfair Matrica (5x5) ---")
    for red in matrica:
        print("  ".join(red.upper()))
    print("------------------------------\n")

def nadji_poziciju(matrica, slovo):
    for r in range(5):
        for k in range(5):
            if matrica[r][k] == slovo:
                return r, k

def playfair_process(tekst, kljuc, smer=1):
    """
    smer=1  za šifrovanje
    smer=-1 za dešifrovanje
    """
    matrica = kreiraj_matricu(kljuc)
    # Ako dešifrujemo, tekst je već spreman (paran broj slova bez duplikata u parovima)
    if smer == 1:
        tekst = pripremi_tekst(tekst, za_sifrovanje=True)
    
    rezultat = ""
    for i in range(0, len(tekst), 2):
        r1, k1 = nadji_poziciju(matrica, tekst[i])
        r2, k2 = nadji_poziciju(matrica, tekst[i+1])
        
        if r1 == r2:
            # PRAVILO ISTOG REDA: Pomeraj za smer (desno/levo) uz modulo 5
            rezultat += matrica[r1][(k1 + smer) % 5]
            rezultat += matrica[r2][(k2 + smer) % 5]
        elif k1 == k2:
            # PRAVILO ISTE KOLONE: Pomeraj za smer (dole/gore) uz modulo 5
            rezultat += matrica[(r1 + smer) % 5][k1]
            rezultat += matrica[(r2 + smer) % 5][k2]
        else:
            # PRAVILO PRAVOUGAONIKA: Zamena kolona (isto za oba smera)
            rezultat += matrica[r1][k2]
            rezultat += matrica[r2][k1]
            
    return rezultat

# --- GLAVNI PROGRAM ---
poruka = "instruments"
kljuc = "Monarchy"

# 1. Kreiranje i prikaz matrice
matrica = kreiraj_matricu(kljuc)
prikazi_matricu(matrica)

# 2. Šifrovanje
sifrovano = playfair_process(poruka, kljuc, smer=1)
print(f"Originalna poruka: {poruka}")
print(f"Šifrovani tekst:   {sifrovano}")

# 3. Dešifrovanje
desifrovano = playfair_process(sifrovano, kljuc, smer=-1)
print(f"Dešifrovani tekst: {desifrovano}")