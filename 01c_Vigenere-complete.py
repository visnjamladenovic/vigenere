# Sta ako zelimo da pri sifrovanju malo slovo ostane malo slovo, a veliko ostane veliko. 
# Uradite sami: da simbol koji nije slovo ostane nepromenjen.
def vigenere_encrypt(text, key):
    encrypted_text = []
    key_length = len(key)
    
    for i, char in enumerate(text):
        if char.isalpha():  # Proverava da li je karakter slovo
            # Određuje pomak za trenutni karakter ključa (ciklički)
            key_char = key[i % key_length]
            shift = ord(key_char.lower()) - ord('a') # redni broj indeksa, ali ne pravi razliku za mala i velika slova u ključu
            
            # Šifriranje velikih i malih slova
            if char.isupper():
                encrypted_char = chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
            else:
                encrypted_char = chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
            
            encrypted_text.append(encrypted_char)
        else:
            encrypted_text.append(char)  # Ostavlja ne-alfabetske karaktere nepromenjene
    
    return ''.join(encrypted_text) # spajamo listu karaktera u jedan povezani niz (rec) tih karaktera

def vigenere_decrypt(encrypted_text, key):
    decrypted_text = []
    key_length = len(key)
    
    for i, char in enumerate(encrypted_text):
        if char.isalpha():
            key_char = key[i % key_length]
            shift = ord(key_char.lower()) - ord('a')
            
            if char.isupper():
                decrypted_char = chr((ord(char) - ord('A') - shift) % 26 + ord('A'))
            else:
                decrypted_char = chr((ord(char) - ord('a') - shift) % 26 + ord('a'))
            
            decrypted_text.append(decrypted_char)
        else:
            decrypted_text.append(char)
    
    return ''.join(decrypted_text)

# Primer upotrebe
text = "HeLlO wOrLd"
key = "KeY"
encrypted = vigenere_encrypt(text, key)
print(f"Originalni tekst: {text}")
print(f"Šifrirani tekst: {encrypted}")

# Test dešifriranja
decrypted = vigenere_decrypt(encrypted, key)
print(f"Dešifrirani tekst: {decrypted}")