# Definišemo abecedu za šifrovanje (velika slova engleskog alfabeta)
# Svi proračuni će se vršiti modulo dužina ove abecede (26)
ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

# Kreiramo rečnike za brzu konverziju slova u brojeve i obrnuto
# Npr. 'A' je 0, 'B' je 1, ..., 'Z' je 25
CHAR_TO_INT = {char: i for i, char in enumerate(ALPHABET)}
INT_TO_CHAR = {i: char for i, char in enumerate(ALPHABET)}

def clean_text(text):
    """
    Čisti ulazni tekst:
    - Prebacuje sva slova u velika slova.
    - Uklanja sve znakove koji nisu slova iz alfabeta (npr. razmake, brojeve, simbole).
    Ovo je neophodno jer Vigenere šifra radi samo sa karakterima alfabeta.
    """
    # Filtriramo samo alfabetske znakove i konvertujemo ih u velika slova
    #return  ''.join([c for c in text if c.isalpha()]).upper()
    return  ''.join([c for c in text if c in ALPHABET])
    #return ''.join(filter(str.isalpha, text)).upper()# str je ugrađena klasa (tip podataka) za stringove

def vigenere_autokey_encrypt(plaintext, keyword):
    """
    Šifruje ulazni tekst (plaintext) koristeći Vigenere šifru sa autoključem.
    Parametri:
    - plaintext (str): Čisti tekst koji treba šifrovati.
    - keyword (str): Početna ključna reč.
    Vraća:
    - str: Šifrovani tekst (ciphertext).
    """
    # Pripremamo čisti tekst i ključnu reč
    cleaned_plaintext = clean_text(plaintext)
    cleaned_keyword = clean_text(keyword)

    # Lista za pohranjivanje šifrovanih brojeva (pre konverzije u slova)
    ciphertext_numbers = []

    # Prolazimo kroz svaki karakter čistog teksta
    for i in range(len(cleaned_plaintext)):
        # Trenutni karakter čistog teksta
        p_char = cleaned_plaintext[i]
        p_num = CHAR_TO_INT[p_char] # Konvertujemo ga u broj

        # Trenutni karakter ključa
        # Ključ se generiše: prvo ključna reč, zatim čisti tekst
        if i < len(cleaned_keyword):
            # Dok nismo iskoristili celu ključnu reč, koristimo njene karaktere
            k_char = cleaned_keyword[i]
        else:
            # Kada je ključna reč iscrpljena, ključ postaje karakter iz samog čistog teksta.
            # Indeks za čisti tekst je tekući indeks 'i' minus dužina ključne reči.
            k_char = cleaned_plaintext[i - len(cleaned_keyword)]
        
        k_num = CHAR_TO_INT[k_char] # Konvertujemo ga u broj

        # Formula za šifrovanje: Ci = (Pi + Ki) mod 26
        c_num = (p_num + k_num) % len(ALPHABET)
        ciphertext_numbers.append(c_num)

    # Konvertujemo listu brojeva nazad u šifrovani tekst
    return "".join(INT_TO_CHAR[num] for num in ciphertext_numbers)

def vigenere_autokey_decrypt(ciphertext, keyword):
    """
    Dešifruje ulazni šifrovani tekst (ciphertext) koristeći Vigenere šifru sa autoključem.
    Parametri:
    - ciphertext (str): Šifrovani tekst koji treba dešifrovati.
    - keyword (str): Početna ključna reč (ista ona koja je korištena za šifrovanje).
    Vraća:
    - str: Dešifrovani tekst (plaintext).
    """
    # Pripremamo šifrovani tekst i ključnu reč
    cleaned_ciphertext = clean_text(ciphertext)
    cleaned_keyword = clean_text(keyword)

    # Inicijalizujemo efektivni ključ za dešifrovanje.
    # Prvi dio ključa je početna ključna reč.
    # Nakon toga, ključ se "produžuje" dešifrovanim čistim tekstom.
    # Koristimo listu za `effective_key_stream` da bismo mogli dodavati karaktere
    effective_key_stream = list(cleaned_keyword)
    
    # Lista za pohranjivanje dešifrovanih brojeva
    plaintext_numbers = []

    # Prolazimo kroz svaki karakter šifrovanog teksta
    for i in range(len(cleaned_ciphertext)):
        # Trenutni karakter šifrovanog teksta
        c_char = cleaned_ciphertext[i]
        c_num = CHAR_TO_INT[c_char] # Konvertujemo ga u broj

        # Trenutni karakter ključa
        # Ključ se generiše: prvo ključna reč, zatim *dešifrovani* čisti tekst
        k_char = effective_key_stream[i] # Koristimo karakter iz dinamički rastućeg ključnog streama
        k_num = CHAR_TO_INT[k_char] # Konvertujemo ga u broj

        # Formula za dešifrovanje: Pi = (Ci - Ki) mod 26
        # Dodajemo len(ALPHABET) pre modulo operacije da osiguramo pozitivan rezultat
        p_num = (c_num - k_num + len(ALPHABET)) % len(ALPHABET)
        plaintext_numbers.append(p_num)

        # Ako smo iskoristili celu ključnu reč, dodajemo sljedeći *dešifrovani*
        # karakter u efektivni ključni stream za buduće iteracije. Ovo je ključno za ispravno dešifrovanje.
        # Dodajemo ga tek NAKON što smo ga dešifrovali.
        effective_key_stream.append(INT_TO_CHAR[p_num])

    # Konvertujemo listu brojeva nazad u dešifrovani tekst
    return "".join(INT_TO_CHAR[num] for num in plaintext_numbers)

# --- Primer za vežbe ---
if __name__ == "__main__":
    print("--- Vigenere šifra sa autoključem ---")

    # 1. Definišemo čisti tekst i ključnu reč
    plain_text_original = "Ovo je tajna poruka koju saljemo studentima. Potrudite se da je niko ne presretne."
    key_word = "SIFRA" # Kratka ključna reč

    print(f"\nOriginalni čisti tekst:\n'{plain_text_original}'")
    print(f"Ključna reč:\n'{key_word}'")

    # 2. Šifrovanje
    encrypted_text = vigenere_autokey_encrypt(plain_text_original, key_word)
    print(f"\nŠifrovani tekst:\n'{encrypted_text}'")

    # 3. Dešifrovanje
    decrypted_text = vigenere_autokey_decrypt(encrypted_text, key_word)
    print(f"\nDešifrovani tekst:\n'{decrypted_text}'")

    # 4. Verifikacija
    # Uklonimo razmake i nealfabetske znakove iz originalnog teksta za poređenje
    cleaned_original = clean_text(plain_text_original)
    print(f"\nDa li se dešifrovani tekst podudara sa očišćenim originalom? {decrypted_text == cleaned_original}")

    print("\n--- Dodatni primer sa kraćim tekstom za ručno praćenje ---")
    short_plain_text = "TAJNA PORUKA"
    short_key_word = "KLJUC"
    print(f"\nČisti tekst: '{short_plain_text}'")
    print(f"Ključ: '{short_key_word}'")

    short_encrypted = vigenere_autokey_encrypt(short_plain_text, short_key_word)
    print(f"Šifrovano: '{short_encrypted}'")
    
    short_decrypted = vigenere_autokey_decrypt(short_encrypted, short_key_word)
    print(f"Dešifrovano: '{short_decrypted}'")
    print(f"Podudaranje: {short_decrypted == clean_text(short_plain_text)}")