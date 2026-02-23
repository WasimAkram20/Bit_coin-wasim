@echo off
echo Installing dependencies...
pip install -r backend/requirements.txt

echo.
echo Fetching initial data...
python backend/utils.py

echo.
echo Starting Flask Server...
echo Open http://localhost:5000 in your browser.
python backend/app.py
pause
