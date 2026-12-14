import hashlib
import csv


passwords = [
    "password123",
    "CrazyThingHere"

]

with open("../Hashes/hashes.txt","w") as hash_file:
    for password in passwords:
        hashed = hashlib.md5( #converts the password into a hash
            password.encode("utf-8")
        ).hexdigest()

        hash_file.write(hashed +"\n")#writes the hash to the file
with open("../Results/passwords_list","w",newline="") as csv_file:
    writer = csv.writer(csv_file)
    writer.writerow(["Test Password","MD5 Hash"])

    for password in passwords:
        hashed = hashlib.md5(
            password.encode("utf-8")
        ).hexdigest()

    writer.writerow([password,hashed])

print("Generated Hashes.")