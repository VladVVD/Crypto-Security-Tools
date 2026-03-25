# Ransomware Proof of Concept (PoC) Simulator

![Python](https://img.shields.io/badge/python-3.x-blue.svg)
![Cryptography](https://img.shields.io/badge/cryptography-Fernet-green.svg)
![Concept](https://img.shields.io/badge/Concept-Educational-orange.svg)

> **DISCLAIMER**
> This project is a **Proof of Concept (PoC)** created strictly for educational purposes, malware analysis research, and understanding cryptography in cybersecurity. Do not use this software for malicious purposes. The author is not responsible for any misuse or damage caused by this code.

## Overview
This tool simulates the basic behavior of crypto-malware (ransomware) by encrypting and decrypting files using symmetric cryptography (`Fernet` / AES-128-CBC). It is designed with a "Defense in Depth" approach to ensure it can **only** run in controlled sandbox environments and cannot accidentally damage real systems.

## Safety Mechanisms (Defense in Depth)
To prevent accidental execution and ensure safe research, this script incorporates three layers of strict safeguards:
1. **Directory Whitelisting (The Sandbox):** The script will immediately abort unless the target directory name contains the string `POC_SAFE_ZONE`.
2. **Extension Whitelisting:** It will only encrypt files explicitly listed in the allowed extensions (e.g., `*.poc_test`). System files, documents, and personal files are completely ignored.
3. **Explicit User Consent:** Execution requires the user to type `I UNDERSTAND` before any encryption process begins.

## Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/VladVVD/Crypto-Security-Tools.git
   cd Crypto-Security-Tools
   ```
   

2. Install the required cryptography library:
   ```bash
   pip install cryptography
   ```
    
## Usage

First, create a safe testing directory and add some files:
```bash
mkdir POC_SAFE_ZONE
echo "Secret data" > POC_SAFE_ZONE/test1.poc_test
```

**To Encrypt:**
```bash
python Ransomware_PoC.py -e -t ./POC_SAFE_ZONE
```
*(This will generate a hidden `poc_key.key` file and encrypt the allowed files, appending `.encrypted` to them).*

**To Decrypt:**
```bash
python Ransomware_PoC.py -d -t ./POC_SAFE_ZONE
```
*(This will read the `poc_key.key` and restore the files to their original state).*

Technical Details
Encryption Standard: symmetric encryption built on top of AES in CBC mode with a 128-bit key (via Python's cryptography.fernet).

Key Management: In this PoC, the symmetric key is stored locally as a hidden file. Note: In real-world threats, this symmetric key would be encrypted with an asymmetric public key (e.g., RSA) embedded in the malware payload.

---

## Tool 2: Caesar Cipher Toolkit
A command-line utility demonstrating classical cryptography. This tool implements the Caesar cipher (shift cipher) and includes an automated brute-force module for cryptanalysis.

### Features
* **Case-Preserving:** Accurately shifts both uppercase and lowercase letters while ignoring numbers and punctuation.
* **Brute-Force Module:** Automatically iterates through all 26 possible shifts to crack an intercepted ciphertext without knowing the key.
* **Session Memory:** Temporarily saves the last encrypted/decrypted string during the session for rapid testing.

### Usage
Run the script interactively:
```bash
python Caesar_Cipher_Tool.py
