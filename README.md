# 📊 WealthTrace AI

> Personal expense tracking, budgeting, and financial insights web application.

## 👤 Developer

* **Name:** Shreya Tiwari
* **Enrollment ID:** b2555r101a1090
* **Department:** Computer Science & Information Technology
* **Institution:** AKS University

## 🚀 Overview

WealthTrace AI is a Flask-based expense tracker that helps users manage transactions, track budgets, view financial summaries, and export reports.

**Tech Stack:** Python, Flask, SQLite, SQLAlchemy, Pandas, NumPy, OpenPyXL, and ReportLab.

## 🏗️ Architecture

```text
Browser → Flask Application → SQLAlchemy ORM → SQLite Database
                    ↓
          Budget Analysis & Report Generation
```

## ⚙️ Run Locally on Windows

**Required:** Python 3.11+, VS Code, and internet. While installing Python, select **Add Python to PATH**.

Open the project folder in VS Code. It must contain `app.py` and `requirements.txt`.

Open Terminal and run:

```powershell
py -m venv .venv
.venv\Scripts\activate
```

Install smaller packages first:

```powershell
python -m pip install Flask==3.0.2 Flask-SQLAlchemy==3.1.1 Flask-Login==0.6.3 Werkzeug==3.0.1 openpyxl==3.1.2 reportlab==4.1.0 --timeout 900 --retries 15 --no-cache-dir
```

Install NumPy and Pandas separately:

```powershell
python -m pip install "numpy>=1.26.4" --timeout 900 --retries 15 --no-cache-dir
python -m pip install "pandas>=2.2.1" --timeout 900 --retries 15 --no-cache-dir
```

Install remaining dependencies and start the app:

```powershell
python -m pip install -r requirements.txt --timeout 900 --retries 15 --no-cache-dir
python app.py
```

Open the URL shown in the terminal, usually:

```text
http://127.0.0.1:5000
```

To stop the server, press `Ctrl + C`.

## 🔁 Run Again Later

```powershell
.venv\Scripts\activate
python app.py
```

## 🛠️ Quick Fixes

| Problem                          | Solution                                                                |
| -------------------------------- | ----------------------------------------------------------------------- |
| `requirements.txt` not found     | Run `dir`; enter the folder containing `app.py` and `requirements.txt`. |
| `CREATE_VENV.UPGRADE_PIP_FAILED` | Run `py -m venv .venv --without-pip`, then `py -m ensurepip --upgrade`. |
| `ReadTimeoutError`               | Run the failed install command again with stable internet.              |
| PowerShell error near `>`        | Use package commands in quotes, e.g. `"pandas>=2.2.1"`.                 |
