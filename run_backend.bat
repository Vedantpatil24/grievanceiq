@echo off
cd /d "%~dp0Python_codes"
python -m uvicorn main:app --host 127.0.0.1 --port 8000
