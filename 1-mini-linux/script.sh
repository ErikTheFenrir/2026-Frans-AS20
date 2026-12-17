#!/bin/bash




echo "=========================================================="
echo "SYSTEMINFO - LINUX"
echo "=========================================================="
echo ""

echo "[*] -- Användare med aktivt shell--"
grep "sh$" /etc/passwd | cut -d: -f1

echo ""

echo "Kommando 1:"
uname -a
echo ""

echo "Kommando 2"
whoami
echo ""

echo "Kommando 3"
id
echo ""

echo "Kommando 4"
who
echo ""

echo "Kommando 5"
uptime
echo ""

echo "Kommando 6"
ip a
echo ""

echo "Kommando 7"
ip route
echo ""

echo "Kommando 8"
df -h
echo ""

echo "Kommando 9"
free -h
echo ""

echo "Kommando 10"
lscpu
echo ""








