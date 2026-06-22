# Generišemo ključ na osnovu unetog teksta
import string

myAlphabet = string.printable
LengthMyAlphabet = len(myAlphabet)


# Funkcija za šifrovanje
def VigenereCipher(message, keyWord):
    cipherText = ''
    keyWordLength = len(keyWord)

    for i in range(keyWordLength):
        y = (myAlphabet.index(message[i]) + myAlphabet.index(keyWord[i])) % LengthMyAlphabet
        cipherText += myAlphabet[y]
    for i in range(keyWordLength, len(message)):   # posle ključa koristi originalni tekst sa početka
        y = (myAlphabet.index(message[i]) + myAlphabet.index(message[i-keyWordLength])) % LengthMyAlphabet 
        cipherText += myAlphabet[y]
    return cipherText

# Funkcija za dešifrovanje
def VigenereDecipher(cipheredText, keyWord):
    decipheredText = ''
    keyWordLength = len(keyWord)

    for i in range(keyWordLength):
        y = (myAlphabet.index(cipheredText[i]) - myAlphabet.index(keyWord[i])) % LengthMyAlphabet
        decipheredText += myAlphabet[y]
    for i in range(keyWordLength, len(cipheredText)):  # posle ključa koristi originalni tekst (dešifrovani) sa početka
        y = (myAlphabet.index(cipheredText[i]) - myAlphabet.index(decipheredText[i-keyWordLength])) % LengthMyAlphabet
        decipheredText += myAlphabet[y]
    return decipheredText


def main():
    message = input('Unesite poruku: ')        
    key = input('Unesite ključnu reč: ')

    cipheredText = VigenereCipher(message, key)
    print('Šifrat za uneti tekst\n', message, '\nje:\n ', cipheredText)

    decipheredText = VigenereDecipher(cipheredText, key)
    print('Dešifrovan tekst za dati šifrat\n', cipheredText, '\nje:\n ', decipheredText)

if __name__ == "__main__":
    main()