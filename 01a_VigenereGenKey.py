# Generišemo ključ na osnovu unetog teksta

def genKey(message, keyWord):
    #key = (keyWord * (len(message)//len(keyWord)+1))[:len(message)]
    key = list(keyWord)
    if len(message) <= len(keyWord):
        return key
    else:
        for i in range(len(message) - len(keyWord)):    # neka su dužine poruke i ključne reči npr. 12 i 5
            key.append(key[i % len(keyWord)])  # tada je: i = 0, 1, 2, 3, 4, 5 => 0, 6 => 1, a očigledno je: 0=5%5, 1=6%5 => key[i%5]        
    return key

# Funkcija za šifrovanje
def VigenereCipher(message, key):
    cipherText = ''
    for i in range(len(message)):
        x = (ord(message[i]) - ord('a') + ord(key[i]) - ord('a')) % 26
        cipherText += chr(x + ord('a'))
    return cipherText

# Funkcija za dešifrovanje
def VigenereDecipher(cipheredText, key):
    decipherText = ''
    # for charC,charK in cipherText,key:
    #     x = (ord(charC) - ord(charK)) % 26
    #     decipherText += chr(x + ord('a'))
    for i in range(len(cipheredText)):
        x = (ord(cipheredText[i]) - ord(key[i])) % 26 #novi indeks
        decipherText += chr(x + ord('a'))
    return decipherText


message = input('Unesite poruku: ').lower()        
keyWord = input('Unesite ključnu reč: ').lower()
key = genKey(message, keyWord)

cipheredText = VigenereCipher(message, key)
print('Šifrat za uneti tekst\n', message, '\nje:\n ', cipheredText)

decipheredText = VigenereDecipher(cipheredText, key)
print('Dešifrovan tekst za dati šifrat\n', cipheredText, '\nje:\n ', decipheredText)