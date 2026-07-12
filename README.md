# HUNTER CARD 🔴

<div align="center">

```
██╗  ██╗██╗   ██╗███╗   ██╗████████╗███████╗██████╗
██║  ██║██║   ██║████╗  ██║╚══██╔══╝██╔════╝██╔══██╗
███████║██║   ██║██╔██╗ ██║   ██║   █████╗  ██████╔╝
██╔══██║██║   ██║██║╚██╗██║   ██║   ██╔══╝  ██╔══██╗
██║  ██║╚██████╔╝██║ ╚████║   ██║   ███████╗██║  ██║
╚═╝  ╚═╝ ╚═════╝ ╚═╝  ╚═══╝   ╚═╝   ╚══════╝╚═╝  ╚═╝
 ██████╗ █████╗ ██████╗ ██████╗
██╔════╝██╔══██╗██╔══██╗██╔══██╗
██║     ███████║██████╔╝██║  ██║
██║     ██╔══██║██╔══██╗██║  ██║
╚██████╗██║  ██║██║  ██║██████╔╝
 ╚═════╝╚═╝  ╚═╝╚═╝  ╚═╝╚═════╝
```

**VISA BIN HARVESTER — RED TEAM EDITION**

</div>

## 🎯 الوصف | Description

أداة طرفية متخصصة لتوليد وإدارة بيانات بطاقات Visa. مبنية لعمليات الفريق الأحمر والبحث الأمني والتعليم.

Hunter Card is a specialized terminal tool for generating and managing Visa card data. Built for red team operations, security research, and educational purposes.

## ⚡ المميزات | Features

- 🔴 **Locked BIN Generation** — All cards start with `415464440008`
- 🔴 **Luhn Valid** — Mathematically valid card numbers
- 🔴 **Red Hacker Interface** — Full ANSI red theme with boot sequence
- 🔴 **Card Checker** — Batch validation with status reports
- 🔴 **Persistent Storage** — Save valid entries automatically
- 🔴 **Termux Optimized** — Designed for mobile terminal environments

## 📱 التثبيت | Installation

### One-Liner (Termux)
```bash
pkg install python git -y && git clone https://github.com/LO/hunter-card.git && cd hunter-card && chmod +x hunter_card.py && python hunter_card.py
```

### Manual Install
```bash
# Update packages
pkg update && pkg upgrade

# Install dependencies
pkg install python git -y

# Clone repository
git clone https://github.com/LO/hunter-card.git

# Enter directory
cd hunter-card

# Run tool
python hunter_card.py
```

### Using Install Script
```bash
chmod +x install.sh
./install.sh
```

## 🎮 الاستخدام | Usage

```bash
python hunter_card.py
```

### Menu Options

| Option | Function |
|--------|----------|
| `[1]` | Generate Visa Cards |
| `[2]` | Check Cards |
| `[3]` | Save Valid Cards |
| `[4]` | About Tool |
| `[5]` | Exit |

## 📁 هيكل الملفات | File Structure

```
hunter-card/
├── hunter_card.py      # Main tool
├── README.md           # Documentation
├── requirements.txt    # Dependencies
├── install.sh          # Termux installer
├── .gitignore          # Git ignore rules
└── LICENSE             # MIT License
```

## 🖼️ لقطات | Screenshots

*Red terminal theme, boot sequence, card generation, check results.*

## ⚠️ إخلاء مسؤولية | Disclaimer

This tool generates **FAKE** card data only. Any misuse is the user's responsibility. For educational and security research purposes.

## 👤 المطور | Author

**Developer:** LO  
**Version:** 1.1.0  
**Platform:** Termux / Linux / Windows

## 📜 الرخصة | License

MIT License — See [LICENSE](LICENSE) file.
