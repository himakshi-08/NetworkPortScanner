# 🕵️‍♂️ Network Port Scanner

Welcome to the **Network Port Scanner**! This is a simple, fast, and beautiful command-line tool built in Python. 

If you are new to cybersecurity, this is a great tool to understand how computers talk to each other and how hackers find ways to break into systems.

---

## 📖 What is a Port Scanner? (Simply Explained)

Imagine your computer (or any server on the internet) is a giant hotel with 65,535 different rooms. Each of these rooms has a door, and these doors are called **"ports."**

- When you run a service (like a website), you are "opening" that specific door (Port 80) so others can enter.
- **Why it matters for Security:** Hackers scan these doors to find which ones are open. If they find an open door running old or insecure software, they can use it to hack into the server.
- **What this tool does:** This Python script acts like a security guard. It quickly knocks on every door (from 1 to 1024) to see which ones are unlocked and listening. Hackers use this to find weaknesses, but Security Professionals use it to find those same weaknesses so they can lock the doors first!

---

## ✨ Features

- **Blazing Fast:** Uses Python's "multithreading" to check hundreds of ports at the exact same time instead of one by one.
- **Beautiful Interface:** Uses the `rich` library to give you a clean, colorful progress bar and a neatly formatted table of your results.
- **Easy to Use:** Designed to be simple for beginners to run and understand.

---

## 🚀 How to Run It

### Step 1: Install the Requirements
You only need to do this once. Open your terminal (Command Prompt, PowerShell, or Mac/Linux Terminal) inside this folder and run:
```bash
pip install -r requirements.txt
```

### Step 2: Run a Scan!
You can scan your own computer, or a public test server (like `scanme.nmap.org`).

**Basic Scan (Checks ports 1 to 1024):**
```bash
python port_scanner.py 127.0.0.1
```
*(Note: `127.0.0.1` means "scan my own computer")*

**Scan a Specific Range (e.g., Ports 20 to 100):**
```bash
python port_scanner.py 127.0.0.1 -s 20 -e 100
```

**Super Fast Scan (using 500 threads):**
```bash
python port_scanner.py 127.0.0.1 -t 500
```

---

## 📊 Example Output

When you run the tool, it will look like this:

```text
Starting scan on target: 127.0.0.1 (127.0.0.1)
Time started: 2026-03-27 20:56:37
Ports to scan: 1 to 1024 (Threads: 100)

⠸ Scanning ports... ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 100% (1024/1024 ports)

Scan Completed! Found open ports:
┏━━━━━━┳━━━━━━━━┳━━━━━━━━━┓
┃ Port ┃ Status ┃ Service ┃
┡━━━━━━╇━━━━━━━━╇━━━━━━━━━┩
│   80 │ OPEN   │ HTTP    │
│  443 │ OPEN   │ HTTPS   │
│  445 │ OPEN   │ SMB     │
└──────┴────────┴─────────┘
```

---

## ⚠️ Disclaimer

This tool is created for **educational purposes only**. You should only scan your own networks, or networks where you have explicit permission to do so. Scanning public servers or networks you do not own can be considered a cyber-attack in many jurisdictions. Stay safe and ethical!
