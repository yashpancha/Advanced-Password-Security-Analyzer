
# Advanced Password Security Analyzer

## Project Overview
The Advanced Password Security Analyzer is a Python Flask-based cybersecurity project that evaluates password strength and identifies common password security weaknesses.

It provides password analysis, security checks, password generation, analysis history, and PDF reports.

## Features

1. Password Strength Analysis
2. Password Entropy Estimation
3. Common Password Detection
4. Password Pattern Detection
5. Security Suggestions
6. Secure Password Generator
7. Risk Level Classification
8. SQLite Analysis History
9. PDF Security Report
10. Automated Testing

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- JavaScript
- zxcvbn
- ReportLab

## Project Structure

```text
pythone yt/
│
├── analyzer/
│   ├── strength.py
│   ├── entropy.py
│   ├── patterns.py
│   ├── common_passwords.py
│   └── suggestions.py
│
├── database/
│   └── db.py
│
├── generator/
│   └── password_generator.py
│
├── reports/
│   └── pdf_report.py
│
├── static/
│   ├── style.css
│   ├── result.css
│   └── script.js
│
├── templates/
│   └── index.html
│
├── tests/
│   └── test_analyzer.py
│
├── app.py
├── requirements.txt
└── README.md
```

## Installation

Install Python and required dependencies.

```bash
pip install -r requirements.txt
```

## Run the Project

```bash
python app.py
```

Open your browser and visit:

http://127.0.0.1:5000

## Run Tests

```bash
python tests/test_analyzer.py
```

## Security and Privacy

- Use dummy test passwords only.
- Actual passwords are not stored in the analysis history.
- Analysis history stores score, strength, risk level, and timestamp.
- Entropy is a theoretical character-pool estimate.
- Common password detection uses a small demonstration list.

## Project Purpose

This project is developed for educational purposes to understand password security, Python programming, web development, and basic cybersecurity concepts.

## Author

Student Cybersecurity Project
