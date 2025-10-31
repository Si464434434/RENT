 # Rent Calculator

Simple Python rent-splitting utilities and a small Tkinter GUI.

Contents
- `Rent.py` - core CLI and compute_split function (Decimal-based).
- `Rent_gui.py` / `RENT/calculator.py` - Tkinter GUI (project has a couple of GUI variants).
- `run_gui.py` - launcher that starts the GUI reliably from project root.
- `run_tests.py` - lightweight test runner (no pytest required).
- `tests/` - pytest-style tests (optional if you install pytest).
- `rent/reent.py` - single-file standalone script (copy-friendly).

Quick start (PowerShell)

1. Change to the project folder:

```powershell
Set-Location -LiteralPath "c:\Users\Lenovo\OneDrive\pythone\Chapter1\Rent Calculator"
```

2. Run tests (no extra installs):

```powershell
python .\run_tests.py
```

3. Run CLI example:

```powershell
python .\Rent.py --rent 1000 --food 500 --units 50 --rate 2 --persons 3
```

4. Run GUI (recommended launcher):

```powershell
python .\run_gui.py
```

How to publish to GitHub

1. Create a new repository on GitHub (no README). 2. Copy the repository URL.
2. Run these commands in PowerShell from the project folder:

```powershell
git init
git add --all
git commit -m "Initial commit: rent calculator"
git branch -M main
git remote add origin <PASTE_YOUR_GITHUB_URL_HERE>
git push -u origin main
```

If GitHub asks for authentication, either use the GitHub CLI (`gh auth login`) or create a Personal Access Token and use it as password for HTTPS.

Notes
- The project uses `decimal.Decimal` for money accuracy.
- If you have trouble with imports when running GUI from subfolders, use `run_gui.py` from the project root.

If you want, I can create the GitHub repo for you (tell me the repo name) and provide the exact commands to run locally.
