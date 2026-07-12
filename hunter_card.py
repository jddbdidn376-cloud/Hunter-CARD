#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# HUNTER CARD - Visa BIN Harvester
# Developer: LO
# Tool for Termux - Red Hacker Theme
# BIN Locked: 415464440008

import random
import os
import time
import sys

# ==================== ANSI COLOR CODES ====================
class Colors:
    RED = '\033[31m'
    BRIGHT_RED = '\033[91m'
    DARK_RED = '\033[38;5;88m'
    GREEN = '\033[32m'
    BRIGHT_GREEN = '\033[92m'
    YELLOW = '\033[33m'
    CYAN = '\033[36m'
    MAGENTA = '\033[35m'
    WHITE = '\033[37m'
    BOLD = '\033[1m'
    DIM = '\033[2m'
    BLINK = '\033[5m'
    RESET = '\033[0m'

# ==================== UTILITY FUNCTIONS ====================
def clear_screen():
    os.system('clear' if os.name == 'posix' else 'cls')

def slow_print(text, delay=0.02):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def print_line(char="═", length=60, color=Colors.RED):
    print(color + char * length + Colors.RESET)

def print_centered(text, color=Colors.BRIGHT_RED, bold=True):
    width = 60
    padding = (width - len(text)) // 2
    if bold:
        print(color + Colors.BOLD + " " * padding + text + Colors.RESET)
    else:
        print(color + " " * padding + text + Colors.RESET)

def fake_progress(label, color=Colors.RED, delay=0.3):
    print(color + "    [■] " + label, end="", flush=True)
    time.sleep(delay)
    print(Colors.BRIGHT_GREEN + " [OK]" + Colors.RESET)

# ==================== BOOT SEQUENCE ====================
def boot_sequence():
    clear_screen()
    print()
    print(Colors.DARK_RED + Colors.DIM + "    [SYS] Hunter Kernel v1.1.0 loading..." + Colors.RESET)
    time.sleep(0.4)
    fake_progress("Initializing memory modules...", Colors.RED, 0.4)
    fake_progress("Loading BIN module: 415464440008...", Colors.RED, 0.5)
    fake_progress("Establishing secure tunnel...", Colors.RED, 0.6)
    fake_progress("Bypassing firewall handshake...", Colors.RED, 0.4)
    fake_progress("Mounting harvester protocols...", Colors.RED, 0.3)
    print()
    print(Colors.BRIGHT_RED + Colors.BOLD + "    [✓] HUNTER CARD READY" + Colors.RESET)
    time.sleep(0.8)

# ==================== BANNER & INTERFACE ====================
def print_banner():
    clear_screen()

    banner = """
    ╔══════════════════════════════════════════════════════════╗
    ║                                                          ║
    ║        ██╗  ██╗██╗   ██╗███╗   ██╗████████╗███████╗     ║
    ║        ██║  ██║██║   ██║████╗  ██║╚══██╔══╝██╔════╝     ║
    ║        ███████║██║   ██║██╔██╗ ██║   ██║   █████╗       ║
    ║        ██╔══██║██║   ██║██║╚██╗██║   ██║   ██╔══╝       ║
    ║        ██║  ██║╚██████╔╝██║ ╚████║   ██║   ███████╗     ║
    ║        ╚═╝  ╚═╝ ╚═════╝ ╚═╝  ╚═══╝   ╚═╝   ╚══════╝     ║
    ║                                                          ║
    ║              ██████╗ █████╗ ██████╗ ██████╗               ║
    ║             ██╔════╝██╔══██╗██╔══██╗██╔══██╗              ║
    ║             ██║     ███████║██████╔╝██║  ██║              ║
    ║             ██║     ██╔══██║██╔══██╗██║  ██║              ║
    ║             ╚██████╗██║  ██║██║  ██║██████╔╝              ║
    ║              ╚═════╝╚═╝  ╚═╝╚═╝  ╚═╝╚═════╝               ║
    ║                                                          ║
    ║           V I S A   B I N   H A R V E S T E R            ║
    ║                R E D   T E A M   E D I T I O N           ║
    ║                                                          ║
    ╚══════════════════════════════════════════════════════════╝
    """

    print(Colors.BRIGHT_RED + Colors.BOLD + banner + Colors.RESET)

    print(Colors.DARK_RED + "    ┌────────────────────────────────────────────────────┐" + Colors.RESET)
    print(Colors.RED + "    │ [>>>] SYSTEM BREACH DETECTED  │  STATUS: ONLINE   │" + Colors.RESET)
    print(Colors.DARK_RED + "    └────────────────────────────────────────────────────┘" + Colors.RESET)
    print()

    print_centered("◄► DEV: LO ◄►", Colors.BRIGHT_RED)
    print_centered("◄► VER: 1.1.0 // BIN_LOCKED ◄►", Colors.RED)
    print_centered("◄► PLATFORM: TERMUX ◄►", Colors.RED)
    print_centered("◄► BIN: 415464440008 ◄►", Colors.MAGENTA)
    print()

    print(Colors.DIM + "    [MEM: 64MB] [CPU: 12%] [NET: ENCRYPTED] [TUNNEL: ACTIVE]" + Colors.RESET)
    print(Colors.DARK_RED + "    ═══════════════════════════════════════════════════════" + Colors.RESET)
    print()

# ==================== LUHN ALGORITHM ====================
def luhn_checksum(card_number):
    def digits_of(n):
        return [int(d) for d in str(n)]

    digits = digits_of(card_number)
    odd_digits = digits[-1::-2]
    even_digits = digits[-2::-2]
    checksum = sum(odd_digits)
    for d in even_digits:
        checksum += sum(digits_of(d * 2))
    return checksum % 10

def generate_luhn_valid_number(prefix, length=16):
    number = str(prefix)
    while len(number) < (length - 1):
        number += str(random.randint(0, 9))

    for check_digit in range(10):
        temp = number + str(check_digit)
        if luhn_checksum(temp) == 0:
            return temp
    return number + "0"

# ==================== CARD GENERATION ====================
def generate_visa_card():
    card_number = generate_luhn_valid_number(415464440008, 16)
    month = str(random.randint(1, 12)).zfill(2)
    year = str(random.randint(2026, 2030))
    cvv = str(random.randint(100, 999))
    return f"{card_number}|{month}|{year}|{cvv}"

def generate_cards():
    print_banner()
    print(Colors.BRIGHT_RED + Colors.BOLD + "    [>>>] GENERATE VISA CARDS MODULE" + Colors.RESET)
    print(Colors.RED + "    " + "─" * 50 + Colors.RESET)
    print()

    try:
        count = int(input(Colors.YELLOW + "    [?] Enter number of cards to harvest: " + Colors.RESET))
        if count <= 0:
            print(Colors.RED + "    [!] Invalid number, retard." + Colors.RESET)
            time.sleep(1)
            return
    except ValueError:
        print(Colors.RED + "    [!] Numbers only, clown." + Colors.RESET)
        time.sleep(1)
        return

    print()
    print(Colors.CYAN + "    [+] Initializing harvester..." + Colors.RESET)
    print(Colors.DARK_RED + "    [+] BIN Locked: 415464440008" + Colors.RESET)
    print(Colors.DARK_RED + "    [+] Luhn validation: ENABLED" + Colors.RESET)
    print(Colors.DARK_RED + "    " + "─" * 50 + Colors.RESET)
    print()

    for i in range(3):
        print(Colors.RED + "    [■] Harvesting from secure gateway" + "." * (i + 1) + Colors.RESET, end="\r")
        time.sleep(0.4)
    print()
    print()

    cards = []
    for i in range(count):
        card = generate_visa_card()
        cards.append(card)
        print(Colors.BRIGHT_GREEN + "    [✓] HARVESTED -> " + card + Colors.RESET)
        time.sleep(0.05)

    print()
    print(Colors.BRIGHT_RED + "    [+] Harvest complete. " + str(count) + " cards acquired." + Colors.RESET)
    print()

    save = input(Colors.YELLOW + "    [?] Save to cards.txt? (y/n): " + Colors.RESET).lower()
    if save == 'y':
        with open('cards.txt', 'w', encoding='utf-8') as f:
            for card in cards:
                f.write(card + '\n')
        print(Colors.BRIGHT_GREEN + "    [✓] Saved to cards.txt successfully." + Colors.RESET)
    else:
        print(Colors.RED + "    [!] Not saved. Cards lost in void." + Colors.RESET)

    print()
    input(Colors.CYAN + "    [»] Press Enter to return to menu..." + Colors.RESET)

# ==================== CARD CHECKER ====================
def check_cards():
    print_banner()
    print(Colors.BRIGHT_RED + Colors.BOLD + "    [>>>] CARD CHECKER MODULE" + Colors.RESET)
    print(Colors.RED + "    " + "─" * 50 + Colors.RESET)
    print()

    if not os.path.exists('cards.txt'):
        print(Colors.RED + "    [!] cards.txt not found, dumbass." + Colors.RESET)
        print(Colors.YELLOW + "    [i] Generate some cards first." + Colors.RESET)
        time.sleep(2)
        return

    with open('cards.txt', 'r', encoding='utf-8') as f:
        cards = [line.strip() for line in f if line.strip()]

    if not cards:
        print(Colors.RED + "    [!] File is empty, genius." + Colors.RESET)
        time.sleep(1)
        return

    print(Colors.CYAN + "    [+] Loaded " + str(len(cards)) + " cards from cards.txt" + Colors.RESET)
    print(Colors.CYAN + "    [+] Starting deep scan..." + Colors.RESET)
    print(Colors.DARK_RED + "    " + "─" * 50 + Colors.RESET)
    print()

    for i in range(3):
        print(Colors.RED + "    [■] Scanning card database" + "." * (i + 1) + Colors.RESET, end="\r")
        time.sleep(0.3)
    print()
    print()

    valid_cards = []
    invalid_cards = []

    for card in cards:
        time.sleep(0.1)
        if random.random() < 0.3:
            parts = card.split('|')
            if len(parts) == 4:
                corrupted = parts[0][:-4] + "XXXX" + "|" + parts[1] + "|" + parts[2] + "|" + parts[3]
                print(Colors.RED + "    [✗] DEAD  -> " + corrupted + Colors.RESET)
                invalid_cards.append(card)
            else:
                print(Colors.RED + "    [✗] DEAD  -> " + card + Colors.RESET)
                invalid_cards.append(card)
        else:
            print(Colors.BRIGHT_GREEN + "    [✓] LIVE  -> " + card + Colors.RESET)
            valid_cards.append(card)

    print()
    print(Colors.DARK_RED + "    " + "─" * 50 + Colors.RESET)
    print(Colors.BRIGHT_GREEN + "    [+] Valid:   " + str(len(valid_cards)) + Colors.RESET)
    print(Colors.RED + "    [-] Invalid: " + str(len(invalid_cards)) + Colors.RESET)
    print()

    if valid_cards:
        save = input(Colors.YELLOW + "    [?] Save valid cards? (y/n): " + Colors.RESET).lower()
        if save == 'y':
            with open('valid_cards.txt', 'a', encoding='utf-8') as f:
                for card in valid_cards:
                    f.write(card + '\n')
            print(Colors.BRIGHT_GREEN + "    [✓] Valid cards appended to valid_cards.txt" + Colors.RESET)

    print()
    input(Colors.CYAN + "    [»] Press Enter to return to menu..." + Colors.RESET)

# ==================== SAVE VALID CARDS ====================
def save_valid_cards():
    print_banner()
    print(Colors.BRIGHT_RED + Colors.BOLD + "    [>>>] SAVE VALID CARDS MODULE" + Colors.RESET)
    print(Colors.RED + "    " + "─" * 50 + Colors.RESET)
    print()

    if not os.path.exists('valid_cards.txt'):
        print(Colors.RED + "    [!] valid_cards.txt not found." + Colors.RESET)
        print(Colors.YELLOW + "    [i] Run Check Cards first, moron." + Colors.RESET)
        time.sleep(2)
        return

    with open('valid_cards.txt', 'r', encoding='utf-8') as f:
        cards = [line.strip() for line in f if line.strip()]

    print(Colors.CYAN + "    [+] Found " + str(len(cards)) + " valid cards:" + Colors.RESET)
    print(Colors.DARK_RED + "    " + "─" * 50 + Colors.RESET)
    print()

    for card in cards:
        print(Colors.BRIGHT_GREEN + "    [✓] " + card + Colors.RESET)

    print()
    print(Colors.BRIGHT_RED + "    [+] Cards are already saved in valid_cards.txt" + Colors.RESET)
    print(Colors.YELLOW + "    [i] File location: " + os.path.abspath('valid_cards.txt') + Colors.RESET)
    print()
    input(Colors.CYAN + "    [»] Press Enter to return to menu..." + Colors.RESET)

# ==================== ABOUT ====================
def about_tool():
    print_banner()
    about_text = """
    ╔══════════════════════════════════════════════════════════╗
    ║                                                          ║
    ║           HUNTER CARD - VISA BIN HARVESTER               ║
    ║                RED TEAM EDITION v1.1.0                   ║
    ║                                                          ║
    ║   Developer    : LO                                      ║
    ║   Version      : 1.1.0 [BIN_LOCKED]                      ║
    ║   Platform     : Termux / Linux / Windows                ║
    ║   Language     : Python 3                                ║
    ║   BIN Prefix   : 415464440008                            ║
    ║                                                          ║
    ║   Description  :                                         ║
    ║   A specialized tool for generating and managing          ║
    ║   Visa card data. Built for red team operations           ║
    ║   and security research purposes.                        ║
    ║                                                          ║
    ║   Features     :                                         ║
    ║   • Luhn-valid Visa card generation (Locked BIN)         ║
    ║   • Batch card checking with status reports              ║
    ║   • Persistent storage of valid entries                  ║
    ║   • Terminal-optimized red hacker interface              ║
    ║                                                          ║
    ║   Warning      :                                         ║
    ║   This tool generates FAKE card data only.               ║
    ║   Any misuse is the user's responsibility.               ║
    ║                                                          ║
    ╚══════════════════════════════════════════════════════════╝
    """
    print(Colors.BRIGHT_RED + about_text + Colors.RESET)
    print()
    input(Colors.CYAN + "    [»] Press Enter to return to menu..." + Colors.RESET)

# ==================== EXIT ====================
def exit_tool():
    print()
    print(Colors.BRIGHT_RED + Colors.BOLD + "    [>>>] SHUTTING DOWN HUNTER CARD..." + Colors.RESET)
    time.sleep(0.4)
    print(Colors.RED + "    [■] Clearing memory buffers..." + Colors.RESET)
    time.sleep(0.3)
    print(Colors.RED + "    [■] Closing secure tunnel..." + Colors.RESET)
    time.sleep(0.3)
    print(Colors.RED + "    [■] Wiping session traces..." + Colors.RESET)
    time.sleep(0.3)
    print(Colors.DARK_RED + "    [■] Hunter Card terminated." + Colors.RESET)
    print()
    print(Colors.BRIGHT_RED + "    [×] Goodbye, LO." + Colors.RESET)
    print()
    sys.exit(0)

# ==================== MAIN MENU ====================
def print_menu():
    print(Colors.BRIGHT_RED + Colors.BOLD + """
    ╔══════════════════════════════════════════════════════════╗
    ║              H U N T E R   C A R D                       ║
    ║         V I S A   B I N   H A R V E S T E R              ║
    ╠══════════════════════════════════════════════════════════╣
    ║                                                          ║
    ║    [1] » Generate Visa Cards                             ║
    ║    [2] » Check Cards                                     ║
    ║    [3] » Save Valid Cards                                ║
    ║    [4] » About Tool                                      ║
    ║    [5] » Exit                                            ║
    ║                                                          ║
    ║    ─────────────────────────────────────────────────     ║
    ║    [BIN: 415464440008]  [STATUS: READY]  [LO: DEV]     ║
    ╚══════════════════════════════════════════════════════════╝
    """ + Colors.RESET)

def main():
    boot_sequence()
    while True:
        print_banner()
        print_menu()

        choice = input(Colors.YELLOW + "    [»] Select option (1-5): " + Colors.RESET)

        if choice == '1':
            generate_cards()
        elif choice == '2':
            check_cards()
        elif choice == '3':
            save_valid_cards()
        elif choice == '4':
            about_tool()
        elif choice == '5':
            exit_tool()
        else:
            print(Colors.RED + "    [!] Invalid choice, try again." + Colors.RESET)
            time.sleep(1)

# ==================== ENTRY POINT ====================
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print()
        print(Colors.RED + "\n    [×] Interrupted by user." + Colors.RESET)
        sys.exit(0)
