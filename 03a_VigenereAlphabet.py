# simbol koji nije u alfabetu ostaje nepromenjen.
def vigenere_encrypt(text, key):
    alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    encrypted_text = [] # ovde test stavljamo u listu
    key = key.upper()
    key_length = len(key)
    
    for i, char in enumerate(text.upper()):
        if char in alphabet:
            # Pronalazi pozicije u alfabetu
            text_pos = alphabet.find(char)
            key_pos = alphabet.find(key[i % key_length])
            
            # Šifriranje: (text_pos + key_pos) mod 26
            encrypted_pos = (text_pos + key_pos) % 26
            encrypted_char = alphabet[encrypted_pos]
            
            encrypted_text.append(encrypted_char)
        else:
            encrypted_text.append(char)  # Ostavlja ne-alfabetske karaktere
    
    return ''.join(encrypted_text)

def vigenere_decrypt(encrypted_text, key):
    alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    decrypted_text = []
    key = key.upper()
    key_length = len(key)
    
    for i, char in enumerate(encrypted_text.upper()):
        if char in alphabet:
            # Pronalazi pozicije u alfabetu
            encrypted_pos = alphabet.find(char)
            key_pos = alphabet.find(key[i % key_length])
            
            # Dešifriranje: (encrypted_pos - key_pos) mod 26
            decrypted_pos = (encrypted_pos - key_pos) % 26
            decrypted_char = alphabet[decrypted_pos]
            
            decrypted_text.append(decrypted_char)
        else:
            decrypted_text.append(char)
    
    return ''.join(decrypted_text)

# Primer upotrebe
text = "HELLO WORLD"
key = "KEY"
encrypted = vigenere_encrypt(text, key)
decrypted = vigenere_decrypt(encrypted, key)

print(f"Original: {text}")
print(f"Šifrirano: {encrypted}")
print(f"Dešifrirano: {decrypted}")