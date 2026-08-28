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
