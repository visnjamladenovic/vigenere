def VigenereCipher(message, keyWord):
    cipherText = ''
    for i in range(len(message)):
        x = (ord(message[i]) - ord('A') + ord(keyWord[i % len(keyWord)]) - ord('A')) % 26
        x += ord('A')
        cipherText += chr(x)
    return cipherText

def VigenereDecipher(cipherText,keyWord):
    origMessage = ''
    for i in range(len(cipherText)):
        x = (ord(cipherText[i]) - ord(keyWord[i % len(keyWord)])) % 26
        x += ord('A')
        origMessage += (chr(x))
    return origMessage


def main():
    message = input('Unesite poruku: ')
    message = message.upper()
    keyWord = input('Unesite ključnu reč: ')

    cipherText = VigenereCipher(message, keyWord)
    decipheredText = VigenereDecipher(cipherText, keyWord)

    print("šifrovan tekst je: ", cipherText)
    print('Dešifrovana poruka je: ', decipheredText)


if __name__ == "__main__":
    main()

# Kada Python interpreter započne čitanje izvornog koda, definiše promenljivu
# __name__ kao string vrednost "__main__" ako je u pitanju .py fajl koji je 
# prosleđen interpreteru kao glavni (od njega započinje izvršavanje koda),
# u suprotnom dobija kao vrednost naziv .py fajla/modula
#
# Na taj način, možemo uslovno pozvati main() ili izvršiti bilo kakav drugi kod
# samo u slučaju kada je taj .py fajl, tj. kada se ne izvršava kao importovani
# modul u drugom .py fajlu; takođe, može se dodati i else blok za izvršavanje
# koda samo u slučaju kada je .py fajl importovan kao modul

# Izvor: https://stackoverflow.com/questions/419163/what-does-if-name-main-do