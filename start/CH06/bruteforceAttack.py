import random
import string
import hashlib
import urllib.request

# password generator

length = 16
chars = string.ascii_letters + string.digits + "!@#$%&*?"

done = False

while done == False:
    password = ""
    for i in range(length):
        password = password + random.choice(chars)

    # check if the password got leaked using haveibeenpwned
    # you have to hash it with sha1 first
    hashed = hashlib.sha1(password.encode()).hexdigest().upper()
    first = hashed[0:5]
    last = hashed[5:]

    url = "https://api.pwnedpasswords.com/range/" + first
    req = urllib.request.Request(url, headers={"User-Agent": "my-password-thing"})
    result = urllib.request.urlopen(req).read().decode()

    found = False
    for line in result.splitlines():
        parts = line.split(":")
        if parts[0] == last:
            found = True

    if found == True:
        print("that password got leaked before, making a new one")
    else:
        print("your password is: " + password)
        print("its not in haveibeenpwned so its good")
        done = True
