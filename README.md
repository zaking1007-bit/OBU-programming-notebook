# OBU Programming Notebook

## CIS 1703 Mid-Term Info
### Setting up Python Environment (Group of code for a task. This is only done one time, in your python directory)
Windows - PowerShell
```
py -m venv cis-1703
cis-1703\Scripts\Activate.ps1
python -m pip install --upgrade
python -m pip install -r requirements.txt
```
Mac - Terminal
```
python3 -m venv cis-1703
source cis-1703/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Activating your environment (when you want to test)
Windows
```
cis-1703\Scripts\Activate.ps1
```
Mac
```
source cis-1703/bin/activate
```

## Running Tests (in your python directory)
```
pytest
```
### On the Mid-Term, there are no Menu Interfaces
