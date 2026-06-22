def pripremi_tekst(tekst):
    # KLJUČNA IZMENA: Standardna zamena slova 'j' sa 'i' (čistiji pristup)
    tekst = tekst.lower().replace(" ", "").replace("j", "i") 
    pročišćen = ""
    i = 0
    # ČISTIJI PRISTUP: Koristi se 'while' ciklus umesto rekurzije za linearni prolaz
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

def kreiraj_matricu(kljuc):
    abeceda = "abcdefghiklmnopqrstuvwxyz"
    kljuc = kljuc.lower().replace(" ", "").replace("j", "i")
    
    puna_lista = []
    for char in kljuc + abeceda:
        if char not in puna_lista:
            puna_lista.append(char)
            
    # KLJUČNA IZMENA: Korišćenje 'List Comprehension' za preglednije pravljenje podlista 5x5
    return [puna_lista[i:i+5] for i in range(0, 25, 5)]

def nadji_poziciju(matrica, slovo):
    for r in range(5):
        for k in range(5):
            if matrica[r][k] == slovo:
                return r, k

def playfair_encrypt(tekst, kljuc):
    matrica = kreiraj_matricu(kljuc)
    tekst = pripremi_tekst(tekst)
    sifrat = ""
    
    for i in range(0, len(tekst), 2):
        r1, k1 = nadji_poziciju(matrica, tekst[i])
        r2, k2 = nadji_poziciju(matrica, tekst[i+1])
        
        if r1 == r2:
            # KLJUČNA IZMENA: MODULO OPERATOR (% 5) umesto IF/ELSE grananja. 
            # Ako je kolona 4, (4+1)%5 postaje 0 (automatski skok na početak reda).
            sifrat += matrica[r1][(k1 + 1) % 5]
            sifrat += matrica[r2][(k2 + 1) % 5]
        elif k1 == k2:
            # Isto važi i za redove - modulo 5 osigurava kružni tok nadole
            sifrat += matrica[(r1 + 1) % 5][k1]
            sifrat += matrica[(r2 + 1) % 5][k2]
        else:
            # Pravilo pravougaonika ostaje isto - zamena kolona čuva redove
            sifrat += matrica[r1][k2]
            sifrat += matrica[r2][k1]
            
    return sifrat

# --- TESTIRANJE ---
poruka = "instruments"
kljuc = "Monarchy"
rezultat = playfair_encrypt(poruka, kljuc)

print(f"Original: {poruka}")
print(f"Kljuc: {kljuc}")
print(f"Sifrat: {rezultat}")