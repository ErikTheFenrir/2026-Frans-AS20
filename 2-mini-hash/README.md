# Övning 2 – mini-hash

Generering och knäckning av MD5-hashade numeriska lösenord (Python + hashcat).

## Password policy
- Tecken: endast siffror [0-9]
- Längd: 10 tecken (fast)
- Nyckelrymd: 10^10 = 10 000 000 000 möjliga lösenord
- Hash: MD5 (endast i utbildningssyfte – MD5 är kryptografiskt osäkert)

## Filer
- `safe-hash.py` – genererar 10 slumpmässiga 10-siffriga lösenord, skriver ut enbart MD5-hashar
- `crack-hash.sh` – knäcker hashar med hashcat (mask-attack)
- `my_passwords.txt` – 10 genererade MD5-hashar

## Användning
Generera hashar:

    python3 safe-hash.py > my_passwords.txt

Knäck med hashcat (10-siffrig mask):

    ./crack-hash.sh my_passwords.txt ?d?d?d?d?d?d?d?d?d?d

Visa knäckta lösenord:

    hashcat -m 0 my_passwords.txt --show

Easy peasy lemon squeezy, all password hashes totally obliterated before my coffee even got cold. 
 [pwned](pwned.png)

Kind Regards 
KingPetrus
