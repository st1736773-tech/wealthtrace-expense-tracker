# 📊 WEALTHTRACE AI : ENTERPRISE CASHFLOW FRAMEWORK
> **Next-Generation Personal Financial Telemetry & Predictive Analytics Engine**

---

## 👤 AUTHOR IDENTIFICATION MATRIX
* **Developer Name:** Shreya Tiwari  
* **Academic Enrolment ID:** b2555r101a1090  
* **Department:** Computer Science & Information Technology  
* **Institution:** AKS University  

---

## 🚀 OVERVIEW & SYSTEM ARCHITECTURE
**WealthTrace AI** is a high-fidelity fintech web ecosystem engineered using a decoupled Python MVC pattern. It parses real-time transaction telemetry, monitors budget thresholds using dynamic guardrails, and renders reactive visual dashboards.

```text
       [ Web Browser UI Client ]
                   │  ▲  (Reactive JSON / HTML5 Streams)
                   ▼  │
         ┌──────────────────┐
         │   Flask Core     │ ◄───► [ SQLite Database Layer ]---

## How to Run This Project on Windows

### Prerequisites

Install these before starting:

* Python 3.11 or newer
* VS Code
* Stable internet connection

While installing Python, make sure to select **Add Python to PATH**.

---

### 1. Extract and Open the Correct Project Folder

Extract the ZIP file and open the folder in VS Code that contains:

```text
app.py
requirements.txt
```

Sometimes ZIP extraction creates two folders with the same name. Open the inner folder that contains the project files.

Open the VS Code terminal:

```text
Terminal → New Terminal
```

Check files:

```powershell
dir
```

If `requirements.txt` is not visible, enter the inner folder:

```powershell
cd .\wealthtrace-expense-tracker-main\
dir
```

---

### 2. Create a Virtual Environment

Run:

```powershell
py -m venv .venv
```

If VS Code gives this error:

```text
CREATE_VENV.UPGRADE_PIP_FAILED
```

Create it manually:

```powershell
py -m venv .venv --without-pip
py -m ensurepip --upgrade
```

---

### 3. Activate the Virtual Environment

```powershell
.venv\Scripts\activate
```

After activation, the terminal should start with:

```text
(.venv)
```

---

### 4. Install Small Required Packages First

Install Flask and other smaller packages first:

```powershell
python -m pip install Flask==3.0.2 Flask-SQLAlchemy==3.1.1 Flask-Login==0.6.3 Werkzeug==3.0.1 openpyxl==3.1.2 reportlab==4.1.0 --timeout 900 --retries 15 --no-cache-dir
```

---

### 5. Install NumPy Separately

NumPy is a large package, so install it separately:

```powershell
python -m pip install numpy>=1.26.4 --timeout 900 --retries 15 --no-cache-dir
```

If PowerShell shows an error because of the `>` symbol, use this command instead:

```powershell
python -m pip install "numpy>=1.26.4" --timeout 900 --retries 15 --no-cache-dir
```

---

### 6. Install Pandas Separately

Pandas is also a large package and may take time to download:

```powershell
python -m pip install pandas>=2.2.1 --timeout 900 --retries 15 --no-cache-dir
```

If PowerShell shows an error because of the `>` symbol, use this command instead:

```powershell
python -m pip install "pandas>=2.2.1" --timeout 900 --retries 15 --no-cache-dir
```

If the internet disconnects or a timeout occurs, run the same Pandas command again.

---

### 7. Install Any Remaining Dependencies

After installing NumPy and Pandas, run:

```powershell
python -m pip install -r .\requirements.txt --timeout 900 --retries 15 --no-cache-dir
```

A successful installation ends with:

```text
Successfully installed ...
```

---

### 8. Run the Application

Run:

```powershell
python app.py
```

If `app.py` is not present, check the files:

```powershell
dir
```

Then run the available main file, for example:

```powershell
python main.py
```

or:

```powershell
python run.py
```

---

### 9. Open the App in Browser

After running the application, the terminal will show a link similar to:

```text
http://127.0.0.1:5000
```

Open that link in your browser.

---

### Stop the Application

Press:

```text
Ctrl + C
```

---

### Run the Project Again Later

Open the project folder in VS Code, then run:

```powershell
.venv\Scripts\activate
python app.py
```

---

### Common Errors

#### `requirements.txt` not found

You are in the wrong folder. Run:

```powershell
dir
cd .\wealthtrace-expense-tracker-main\
dir
```

Install packages only after `requirements.txt` appears in the file list.

#### `CREATE_VENV.UPGRADE_PIP_FAILED`

Use:

```powershell
py -m venv .venv --without-pip
py -m ensurepip --upgrade
.venv\Scripts\activate
```

#### `ReadTimeoutError` or `The read operation timed out`

Run the failed package command again with a stable internet connection:

```powershell
python -m pip install "pandas>=2.2.1" --timeout 900 --retries 15 --no-cache-dir
```

         │  (Routing Engine)│       (SQLAlchemy ORM Mapping)


         └─────────┬────────┘
                   │
                   ▼ (Telemetry Pipes)
         ┌──────────────────┐
         │  AI Inference    │ ───► Generates Financial Guardrails
         │     Engine       │      & Predictive Limit Vectors
         └──────────────────┘
