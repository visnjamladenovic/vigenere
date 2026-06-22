# Kod radi isključivo sa velikim slovima engleskog alfabeta (A-Z).
# Generisanje ključa na osnovu unete ključne reči (ključ je iste dužine kao message)
def genKey(message, keyWord):
    #key = (keyWord * (len(message)//len(keyWord)+1))[:len(message)]
    key = list(keyWord)    # za početak, ključ je jednak ključnoj reči, list je zbog "append"
    if len(message) <= len(keyWord): 
        return key
    else: 
        for i in range(len(message) - len(keyWord)):    # treba dodati još toliko karaktera
            key.append(key[i % len(keyWord)])           # dodati odgovarajući karakter iz ključne reči            
    return key
    

# Funkcija za šifrovanje
def VigenereCipher(message, key):
    cipherText = []
    for i in range(len(message)):
        # Pretvaramo oba slova u opseg 0-25
        m_idx = ord(message[i]) - ord('A')
        k_idx = ord(key[i]) - ord('A')  
        # Sabiramo indekse i vraćamo u ASCII opseg
        x = (m_idx + k_idx) % 26   #Pošto % 26 daje broj od 0 do 25, moramo mu ponovo dodati 65 (ASCII vrednost za 'A') kako bismo dobili ispravan kod za veliko slovo u ASCII tabeli.
        cipherText.append(chr(x + ord('A')))         
    return ''.join(cipherText) #lista pojedinačnih karaktera spoji se u jedan kompaktan tekst (string) 

def VigenereDecipher(cipherText, key):
    openText = []
    for i in range(len(cipherText)):
        # 1. Svedite šifrovano slovo na 0-25 (npr. 'B' postaje 1)
        c_idx = ord(cipherText[i]) - ord('A')
        # 2. Svedite slovo ključa na 0-25 (npr. 'B' postaje 1)
        k_idx = ord(key[i]) - ord('A')
        # 3. Oduzmite indeks ključa od indeksa šifre (mod 26)
        x = (c_idx - k_idx) % 26
        # 4. Vratite rezultat u ASCII opseg (dodajte 65 za 'A')
        openText.append(chr(x + ord('A')))
    return ''.join(openText) #lista pojedinačnih karaktera spoji se u jedan kompaktan tekst (string) 

message = input('Unesite poruku: ')
keyWord = input('Unesite ključnu reč: ')

key = genKey(message, keyWord)
cipherText = VigenereCipher(message, key)

print("Sifrat: ", cipherText) 
print("Desifrovana poruka: ", VigenereDecipher(cipherText, key))