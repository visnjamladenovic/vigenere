# Primer analogan primeru 01, samo što koristimo alfabet koji sadrži sve 
# printabilne karaktere, i ne kreiramo posebno ključ na osnovu ključne reči, 
# jer u slučaju veoma dugih poruka nema smisla kreirati ključ iste dužine 
# kao što je poruka, već se šifriranje može uraditi efikasno i bez toga

import string

myAlphabet = string.printable
LengthMyAlphabet = len(myAlphabet)

# Funkcija za šifrovanje
def VigenereCipher(message, keyWord):
    cipherText = ''
    keyWordLength = len(keyWord)
    for i in range(len(message)):
        y = (myAlphabet.index(message[i]) + myAlphabet.index(keyWord[i % keyWordLength])) % LengthMyAlphabet # novi indeks
        cipherText += myAlphabet[y] # novi karakter
    return cipherText

#.index() (Radi sa listama i stringovima): Traži element i vraća njegovu poziciju. 
# Ako element ne postoji, program izbacuje grešku (ValueError) i prekida izvršavanje.
# pošto u kriptografiji često imamo karaktere koji nisu u alfabetu (razmaci, znaci pitanja, brojevi), 
# korišćenje .index() može biti opasno jer će program "pucati" na svakom nepoznatom znaku.
#if message[i] in myAlphabet: # zato bi morali proveravati 
#   idx = myAlphabet.index(message[i])
#.find() (Radi ISKLJUČIVO sa stringovima, ne radi sa listama.): Traži podstring i vraća poziciju. 
# Ako element ne postoji, vraća -1. 

# for i, char in enumerate(message):
#     if char in myAlphabet: # proveri karaktere teksta
#         p_idx = myAlphabet.index(char)
        
#         k_char = keyWord[i % key_len]
#         if k_char in myAlphabet: # proveri karaktere ključa
#             k_idx = myAlphabet.index(k_char)
#             y = (p_idx + k_idx) % n
#             cipher_list.append(myAlphabet[y])
#         else:
#             # Alternativa: ako slovo ključa nije u alfabetu, 
#             # možemo tretirati kao da je pomak 0 (ne šifrujemo to slovo)
#             cipher_list.append(char)
#     else:
#         cipher_list.append(char)


# Funkcija za dešifrovanje
def VigenereDecipher(cipheredText, keyWord):
    decipherText = ''
    keyWordLength = len(keyWord)
    for i in range(len(cipheredText)):
        x = (myAlphabet.index(cipheredText[i]) - myAlphabet.index(keyWord[i % keyWordLength])) % LengthMyAlphabet
        decipherText += myAlphabet[x]
    return decipherText


def main():
    message = input('Unesite poruku: ')        
    key = input('Unesite ključnu reč: ')

    cipheredText = VigenereCipher(message, key)
    print('Šifrat za uneti tekst\n', message, '\nje:\n ', cipheredText)

    decipheredText = VigenereDecipher(cipheredText, key)
    print('Dešifrovan tekst za dati šifrat\n', cipheredText, '\nje:\n ', decipheredText)

if __name__ == "__main__":
    main()