#!/bin/bash
# HUNTER CARD - Termux Installer
# Developer: LO
# Version: 1.1.0

echo ""
echo "[>>>] HUNTER CARD INSTALLER"
echo "[>>>] VISA BIN HARVESTER"
echo ""

sleep 0.5

echo "[*] Updating package list..."
pkg update -y

echo "[*] Installing Python..."
pkg install python -y

echo "[*] Checking installation..."
python3 --version

echo "[*] Setting permissions..."
chmod +x hunter_card.py

echo ""
echo "[✓] Installation complete!"
echo ""
echo "[»] Run the tool with:"
echo "    python hunter_card.py"
echo ""
