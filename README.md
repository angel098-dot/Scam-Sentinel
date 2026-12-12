# Scam Sentinel

Fraud detection for phone calls and emails (AI and ML project by Angel, BCA AI & ML, Lovely Professional University, Roll No RD1P2611B52).

Paste an email or a call transcript and the page gives a fraud risk score. It combines a Naive Bayes text model, trained in the browser, with rule-based scam signals.

## What is in this folder

| File | Purpose |
|---|---|
| `index.html` | The whole project: the web page, the model and the rules |
| `messages.csv` | The 40 labelled sample messages (1 = fraud, 0 = safe) |
| `train_model.py` | Optional Python (scikit-learn) version of the model |
| `Scam Sentinel Project Report.docx` | The written project report |
| `README.md` | This file |

## Run it on localhost with PowerShell

Open PowerShell (press the Windows key, type `PowerShell`, press Enter). Run each step in order.

### Step 1: Find the downloaded zip file

```powershell
Get-ChildItem "$env:USERPROFILE\Downloads" -Filter "scam-sentinel*.zip" | Select-Object FullName
```

The path printed is the exact location of the zip. If nothing is printed, search your whole user folder:

```powershell
Get-ChildItem $env:USERPROFILE -Recurse -Filter "scam-sentinel*.zip" -ErrorAction SilentlyContinue | Select-Object FullName
```

### Step 2: Extract it to Documents

```powershell
Expand-Archive -Path "$env:USERPROFILE\Downloads\scam-sentinel.zip" -DestinationPath "$env:USERPROFILE\Documents" -Force
```

Your project files are now in `C:\Users\<your-name>\Documents\scam-sentinel`.

### Step 3: Go into the project folder

```powershell
cd "$env:USERPROFILE\Documents\scam-sentinel"
dir
```

You should see `index.html`, `messages.csv`, `train_model.py`, `README.md` and the report.

### Step 4: Check that Python is installed

```powershell
python --version
```

If you get an error, try `py --version`. If Python is missing, install it, then close and reopen PowerShell:

```powershell
winget install Python.Python.3.12
```

### Step 5: Start the local server

```powershell
python -m http.server 8000
```

(Use `py -m http.server 8000` if `python` did not work in Step 4.) Leave this window open while you use the project.

### Step 6: Open the project

Open a second PowerShell window and run:

```powershell
Start-Process "http://localhost:8000"
```

Or type `http://localhost:8000` in your browser. The Detector page opens with a sample scam call already loaded.

### Step 7: Stop the server

Go back to the first PowerShell window and press `Ctrl + C`.

## Quick option without a server

The page needs no server. From the project folder you can open it directly:

```powershell
Start-Process .\index.html
```

## Optional: run the Python model

```powershell
cd "$env:USERPROFILE\Documents\scam-sentinel"
pip install scikit-learn pandas joblib
python train_model.py
```

It prints precision, recall and F1 on held-out messages, saves `fraud_model.joblib` and scores two example messages.

## Find the project folder again later

```powershell
Get-ChildItem $env:USERPROFILE -Recurse -Filter "index.html" -ErrorAction SilentlyContinue | Where-Object { $_.Directory.Name -eq "scam-sentinel" } | Select-Object FullName
```

To open that folder in File Explorer:

```powershell
explorer "$env:USERPROFILE\Documents\scam-sentinel"
```

## Troubleshooting

- **Port 8000 is already in use:** use another port, for example `python -m http.server 8080`, then open `http://localhost:8080`.
- **`python` is not recognized:** use `py`, or install Python with the winget command in Step 4.
- **Fonts look plain:** the page loads Google Fonts, so it needs an internet connection for the exact fonts. Everything else works offline.
- **Expand-Archive cannot find the zip:** use the path printed in Step 1 as the `-Path` value.
