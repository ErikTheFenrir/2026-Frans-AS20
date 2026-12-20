import platform
system = platform.system()

if system == "Windows":
    #Fortsätt med Windows-specifik kod
    print("Windows upptäckt. Scriptet fortsätter..")

elif system == "Linux":
    print("Linux upptäckt. Detta script är avsett för Windows.")
    exit()

elif system == "Darwin":
    print("macOS upptäckt. Detta script är avsett för Windows")
    exit()

else: 
    print(f"Okänt operativsystem ({system}). Detta script är avsett för Windows. Avbryter körning!")
    exit()




#Vi skriver ett AV signatur baserat på EICAR-tesfil, innehållet är helt
#ofarligt och kommer inte att skada systemet.

import hashlib

#Använd raw string (r"...") så att \P bevaras exakt byte för byte
eicar_str = r"X5O!P%@AP[4\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*"

#Beräkna SHA-256 IOC och skriv ut en klickbar länk till VirusToal
sha256_hash = hashlib.sha256(eicar_str.encode("utf-8")).hexdigest()
print (f"[*] EICAR SHA-256 : {sha256_hash}")
print(f"[*] VirusTotal     : https://www.virustotal.com/gui/file/{sha256_hash}")



import time



try:
    filename = "AV_TEST_NOT_DANGEROUS.txt"

    with open(filename, "w") as f:
        f.write(eicar_str)

    print("[...CREATING FILE] ----> File 'AV_TEST_NOT_DANGEROUS.txt' has been created")
    print("[...FILE CONTENT] ----> File Contains EICAR test string\n")
    print("##########################################################################")
    print(">>>>>>>> WAITING 3 SECONDS FOR AV/EDR TO RESPOND TO FAKE THREAT <<<<<<<<")
    print("##########################################################################")

    time.sleep(3)

    with open(filename, "r") as f:
        file_contents = f.read()
        #Kontroller om innehållet matchar EICAR-signaturen
        if file_contents == eicar_str:
            print("[!] Filen finns kvar oförändrad. AV/EDR har inte agerat.")

except Exception as e:
        #om ett fel uppstår här pga att filen har tagits bort eller flyttats
    print("[!!!] Filen kunde inte läsas!")
    print("[!!!] AV har tagit bort/karantär filen.")
    print("[---] Din AV/EDR-lösning är helt fungerande och skyddar mot kända virus-signaturer.")
