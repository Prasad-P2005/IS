# pip install pycryptodome
from Crypto.Cipher import DES
from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad

key = b'8bytekey'
cipher = DES.new(key, DES.MODE_ECB)
text = b'HelloDES'

encrypted = cipher.encrypt(pad(text, 8))
decrypted = unpad(cipher.decrypt(encrypted), 8)

print(encrypted)
print(decrypted)