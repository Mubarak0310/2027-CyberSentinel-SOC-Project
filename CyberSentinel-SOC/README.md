# CyberSentinel SOC - Unified Security Threat & Media Forensics Platform

## Overview
CyberSentinel SOC is a unified security operations center (SOC) application engineered to deliver multi-layered cyber threat protection and digital media forensic auditing. The platform incorporates a network packet anomaly detector that uses machine learning classifiers to identify malicious network intrusions, DDoS attempts, and port scanning. A specialized URL scanner extracts lexical and structural domain features to detect phishing links in real time. For media security, CyberSentinel integrates cryptographic SHA-256 hash auditing and digital steganography analysis alongside a deep learning deepfake detector that checks video and audio files for synthetic manipulation. CyberSentinel SOC provides security analysts with a centralized command center to combat network threats, digital fraud, and synthetic media disinformation.

## Domain & Source Integration
- **Domain:** Cybersecurity & Media Forensics
- **Combined Source Projects:** Cyber-Guardian, ai deepfake dedctor, python-phishing-url-detection-master, Cyber-Authenticity-Shield
- **Technology Stack:** Python, Streamlit, Scikit-Learn, OpenCV, Cryptography

## How to Run
```bash
cd H:\delivery\files\Batch-2\CyberSentinel-SOC
pip install -r requirements.txt
streamlit run app.py
```
