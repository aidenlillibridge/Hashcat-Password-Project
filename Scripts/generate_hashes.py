import hashlib
import csv


hash_name = input("Enter the name of the hash file: \n")

experiment_num = input("Enter the experiment number: \n")

experiment_name = input("Enter the name of the experiment: \n")

passwords = [
    "password123",
    "CrazyThingHere",
    "Passw0rd",
    "football1",
    "as1as2as3",
    "zzozoskif",
    "password1",
    "blueska",
    "aumner",
    "CAT"
]

with open("../Hashes/"+hash_name+".txt","w") as hash_file:
    for password in passwords:
        hashed = hashlib.md5( #converts the password into a hash
            password.encode("utf-8")
        ).hexdigest()

        hash_file.write(hashed +"\n")#writes the hash to the file
with open("../Results/Experiment "+experiment_num+"/"+experiment_name+".csv","w",newline="") as csv_file:
    writer = csv.writer(csv_file)
    writer.writerow(["Test Password","MD5 Hash"])

    for password in passwords:
        hashed = hashlib.md5(
            password.encode("utf-8")
        ).hexdigest()
        writer.writerow([password,hashed])

print("Generated Hashes.")