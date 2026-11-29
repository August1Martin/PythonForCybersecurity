# Made by August martin 11/29/2026
import random
import hashlib
import urllib.request

# my password generator

chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890!@#$%&*?"

while True:
    password = ""
    for i in range(16):
        password = password + random.choice(chars)

    # check haveibeenpwned to see if the password was leaked
    hashed = hashlib.sha1(password.encode()).hexdigest().upper()

    url = "https://api.pwnedpasswords.com/range/" + hashed[0:5]
    req = urllib.request.Request(url, headers={"User-Agent": "password-generator"})
    result = urllib.request.urlopen(req).read().decode()

    if hashed[5:] in result:
        print("password was leaked, trying again")
    else:
        print("your password is: " + password)
        break
