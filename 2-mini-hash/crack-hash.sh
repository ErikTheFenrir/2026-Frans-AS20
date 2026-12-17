#! /bin/bash
#Enkelt skript för MD5-hashcracking med Hashcat
#Användning: ./crack-hash.sh [HASH-FILE] [MASK]

#Standardinställningar
HASH_FILE="${1:-mina_hashar.txt}"   #1: Sökväg till fil med hashes
MASK="${2:-?d?d?d?d?d}"             #2: Antalet siffror att försöka (Mask)
HASH_TYPE="0"                       #3: 0=MD5 hash mode
ATTACK_MODE="3"                     # Använd mask attack

#Kontrollera att hashcat är installerat
if ! command -v hashcat &> /dev/null; then
	echo "ERROR: Hashcat är inte installerat!"
	echo "Installera med: sudo apt install hashcat."
	exit 1
fi

echo "=== Hashcat Professional MD5 Cracker ==="
hashcat --version | head -n 1
echo "=================="
echo "[*] Startar hashcat..."
echo "=================="

#Kör hashcat
hashcat -m "$HASH_TYPE" -a "$ATTACK_MODE" "$HASH_FILE" "$MASK" -O -w 3 --force

echo "[!] Knäckta lösenord (--show):"
echo "=================="
hashcat -m "$HASH_TYPE" "$HASH_FILE" --show --force
echo "=================="
echo "[*] Hashcat körning slutförd! ALlt ok!"
