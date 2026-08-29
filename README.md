# ◈ CRYPTX — Frequency Analysis & Cryptanalysis

<p align="center">

  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">

  <img src="https://img.shields.io/badge/Tkinter-GUI-FF6F00?style=for-the-badge" alt="Tkinter">

  <img src="https://img.shields.io/badge/Matplotlib-Visualization-11557C?style=for-the-badge&logo=matplotlib&logoColor=white" alt="Matplotlib">

  <img src="https://img.shields.io/badge/PyInstaller-Executable-2C3E50?style=for-the-badge" alt="PyInstaller">

  <img src="https://img.shields.io/badge/Domain-Cybersecurity-00E5FF?style=for-the-badge" alt="Cybersecurity">

  <img src="https://img.shields.io/badge/Platform-Windows-0078D6?style=for-the-badge&logo=windows&logoColor=white" alt="Windows">

</p>

<p align="center">

  <img src="https://img.shields.io/github/stars/keerthanad1105-2005/CRYPTX-Frequency-Analysis?style=flat-square&color=00e5ff" alt="Stars">

  <img src="https://img.shields.io/github/forks/keerthanad1105-2005/CRYPTX-Frequency-Analysis?style=flat-square&color=2979ff" alt="Forks">

  <img src="https://img.shields.io/github/last-commit/keerthanad1105-2005/CRYPTX-Frequency-Analysis?style=flat-square&color=00e676" alt="Last Commit">

  <img src="https://img.shields.io/github/repo-size/keerthanad1105-2005/CRYPTX-Frequency-Analysis?style=flat-square&color=9c27ff" alt="Repo Size">

  <img src="https://img.shields.io/badge/Status-Completed-00e676?style=flat-square" alt="Status">

</p>

---

## 🔐 Overview

**CRYPTX** is a futuristic cybersecurity application designed to perform **frequency analysis and cryptanalysis of monoalphabetic substitution ciphers**.

The system analyzes ciphertext, calculates the frequency of alphabetic characters, generates a graphical frequency spectrum, identifies the most frequent character, and uses standard English letter-frequency patterns to generate probable plaintext mappings.

The project demonstrates how **statistical cryptanalysis can be used to analyze weaknesses in classical substitution ciphers**.

---

## 🎯 Problem Statement

Develop a program to perform frequency analysis on ciphertext generated using a simple substitution cipher.

The system should:

- Count the frequency of each alphabet.
- Display the frequency distribution.
- Generate a histogram/frequency spectrum.
- Identify the most frequent character.
- Compare ciphertext frequency patterns with English frequency.
- Generate probable substitution mappings.
- Demonstrate the vulnerability of simple substitution ciphers to statistical analysis.

---

## 🚀 Key Features

### 📊 Frequency Analysis

- Counts occurrences of A–Z characters.
- Ignores spaces and non-alphabetic characters.
- Calculates frequency percentages.
- Displays a complete frequency table.

### 📈 Live Frequency Spectrum

- Interactive Matplotlib visualization.
- Displays frequency of all 26 alphabets.
- Dynamically scales according to ciphertext.
- Highlights the most frequent character.
- Updates whenever new ciphertext is analyzed.

### 🔎 Most Frequent Character Detection

Automatically identifies the character with the highest frequency.

Example:

```text
Most Frequent Character: R
Frequency: 4

🧠 Statistical Cryptanalysis

Uses standard English letter-frequency patterns to generate probable plaintext mappings.

Example:

Cipher Character    Frequency    Possible Plaintext
---------------------------------------------------
R                   4            E
H                   3            T
K                   2            A

These mappings are statistical predictions and do not guarantee the actual plaintext.

⚔️ Frequency Attack Simulation

CRYPTX demonstrates how a substitution cipher can be attacked using frequency information.

The attack module:

Reads ciphertext.
Calculates character frequencies.
Orders characters by frequency.
Compares them with English frequency.
Generates a probable plaintext mapping.
Reports the potential vulnerability.
🔐 Cipher Operations

The dashboard supports:

Encryption
Decryption
Frequency Analysis
Cryptanalysis
Attack Simulation
🖥️ Futuristic Cybersecurity Dashboard

The application provides a dark cybersecurity-themed interface featuring:

Cyber-style panels
Real-time statistics
Frequency visualization
Cryptanalysis terminal
Security status indicators
Operation controls
🏗️ System Architecture
                    ┌─────────────────────┐
                    │      USER INPUT     │
                    │      CIPHERTEXT     │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │   FREQUENCY ENGINE  │
                    │                     │
                    │   Character Count   │
                    │   Percentage        │
                    └──────────┬──────────┘
                               │
              ┌────────────────┼────────────────┐
              │                │                │
              ▼                ▼                ▼
       ┌────────────┐   ┌─────────────┐  ┌──────────────┐
       │ Frequency  │   │  Histogram  │  │ Most Frequent│
       │   Table    │   │  Spectrum   │  │   Character  │
       └────────────┘   └─────────────┘  └──────────────┘
              │                │                │
              └────────────────┼────────────────┘
                               ▼
                    ┌─────────────────────┐
                    │ ENGLISH FREQUENCY   │
                    │     COMPARISON      │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │   CRYPTANALYSIS     │
                    │ PROBABLE MAPPINGS   │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │  ATTACK SIMULATION  │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │ SECURITY ASSESSMENT │
                    └─────────────────────┘
🧮 Frequency Analysis Method

Frequency analysis is a classical cryptanalytic technique.

In English text, some letters occur more frequently than others.

A commonly observed frequency order begins approximately with:

E T A O I N S H R

For a ciphertext:

ZIT JXOEA WKGVF YGB PXDHL GCTK ZIT SQMN RGU

CRYPTX calculates the occurrence of every alphabet.

The resulting frequency distribution can then be compared with standard English frequencies.

This allows the system to generate probable substitution mappings.

🔬 Example
Ciphertext
ZIT JXOEA WKGVF YGB PXDHL GCTK ZIT SQMN RGU
Decrypted Text
THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG
Frequency Analysis

The application identifies the frequency of each alphabet and displays the result using:

Frequency table
Histogram
Live spectrum
Most frequent character
Statistical mapping
📊 Dashboard

The CRYPTX dashboard provides a centralized interface for cryptographic analysis.

Main dashboard components
Component	Function
Ciphertext Stream	Accepts input ciphertext
Frequency Spectrum	Visualizes character distribution
Statistics Cards	Shows total and unique characters
Analysis Terminal	Displays analytical results
Cryptanalysis	Generates probable mappings
Attack Simulation	Demonstrates frequency-based attack
Security Status	Indicates analysis/vulnerability state
🛠️ Technologies Used
Technology	Purpose
Python	Core programming language
Tkinter	Graphical user interface
Matplotlib	Frequency visualization
Collections.Counter	Character frequency calculation
String	Alphabet processing
PyInstaller	Windows executable generation
Git	Version control
GitHub	Source-code hosting
📁 Project Structure
CRYPTX-Frequency-Analysis/
│
├── gui.py
│       └── Main futuristic cybersecurity dashboard
│
├── main.py
│       └── Console-based frequency analysis
│
├── cipher.py
│       └── Encryption and decryption functions
│
├── cryptanalysis.py
│       └── Frequency-based cryptanalysis
│
├── english_frequency.py
│       └── Standard English letter-frequency data
│
├── visualization.py
│       └── Visualization utilities
│
├── README.md
│       └── Project documentation
│
└── dist/
        └── CRYPTX.exe
⚙️ Installation
1. Clone the Repository
git clone https://github.com/keerthanad1105-2005/CRYPTX-Frequency-Analysis.git
cd CRYPTX-Frequency-Analysis
2. Install Dependencies
pip install matplotlib

If a requirements file is available:

pip install -r requirements.txt
▶️ Run the Application
Option 1 — Python

Run the graphical dashboard:

python gui.py

Or run the console application:

python main.py
🖥️ Windows Executable

CRYPTX can be packaged as a standalone Windows executable using PyInstaller.

Build command:

pyinstaller --onefile --windowed --name CRYPTX gui.py

The executable will be generated inside:

dist/CRYPTX.exe

You can launch the application by double-clicking:

CRYPTX.exe

No VS Code terminal is required to launch the packaged application.

🎬 Demo

CRYPTX is currently distributed as a Windows desktop application rather than a web application.

▶️ Run Demo

Download/clone the repository and launch:

dist/CRYPTX.exe
🔗 Project Repository

https://github.com/keerthanad1105-2005/CRYPTX-Frequency-Analysis

📹 Demo Video

A demonstration video can be added here:

[Watch CRYPTX Demo](YOUR_DEMO_VIDEO_LINK)
🧪 Test Cases
Test Case	Input	Expected Result
TC01	Valid ciphertext	Frequency table generated
TC02	Alphabetic text	Character frequencies calculated
TC03	Empty input	Input warning displayed
TC04	Mixed case text	Characters normalized to uppercase
TC05	Text with spaces	Spaces ignored
TC06	Text with symbols	Non-alphabetic characters ignored
TC07	Repeated characters	Correct highest frequency detected
TC08	Long ciphertext	Frequency distribution generated
TC09	Cryptanalysis	Probable mappings generated
TC10	Attack simulation	Statistical vulnerability demonstrated
🔐 Security Significance

Simple substitution ciphers preserve the statistical characteristics of the underlying language.

Although each plaintext character is replaced with another character, the frequency relationships between characters can remain observable.

Therefore, an attacker can use:

Ciphertext
     ↓
Frequency Analysis
     ↓
Statistical Comparison
     ↓
Probable Mapping
     ↓
Cryptanalysis

This demonstrates why simple substitution ciphers are not considered secure for modern communication systems.

⚠️ Limitations
Frequency analysis works best with sufficiently long ciphertext.
Short ciphertext may produce unreliable frequency patterns.
English-frequency assumptions may not work well for other languages.
Repeated patterns and unusual vocabulary can affect predictions.
Statistical mappings do not guarantee correct plaintext.
The project focuses on classical substitution ciphers rather than modern cryptographic algorithms.
🚀 Future Enhancements

Possible future improvements include:

 Automated substitution-key recovery
 N-gram frequency analysis
 Dictionary-based plaintext scoring
 Simulated annealing cryptanalysis
 Machine-learning-based cryptanalysis
 Support for multiple languages
 Export analysis reports as PDF
 Interactive frequency comparison
 Web-based version
 Cross-platform executable
 Real-time attack visualization
🎓 Academic Relevance

This project is developed as an Information & Network Security project to demonstrate practical concepts related to:

Classical cryptography
Cryptanalysis
Frequency analysis
Cipher security
Statistical attacks
Confidentiality
Cryptographic vulnerabilities
Security assessment
📚 Learning Outcomes

Through this project, the following concepts are demonstrated:

Understanding substitution ciphers.
Implementing encryption and decryption.
Performing character-frequency analysis.
Creating statistical visualizations.
Applying English letter-frequency patterns.
Performing basic cryptanalysis.
Demonstrating a classical cryptographic attack.
Understanding weaknesses in historical encryption techniques.
Building a cybersecurity-oriented graphical application.
Packaging a Python application as a Windows executable.
👩‍💻 Author

Keerthana D

Information Science & Engineering

⭐ Project

If you find this project useful for learning about classical cryptography and cryptanalysis, consider giving the repository a ⭐.

📜 License

This project is intended for educational and academic purposes.

<p align="center">
◈ CRYPTX

Frequency Analysis • Cryptanalysis • Cybersecurity

Analyze → Compare → Attack → Assess

</p> ```
