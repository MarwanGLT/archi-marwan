@echo off
cd /d "%~dp0"
python outils\prospect_audit.py prospection-cibles\test-toulouse.csv -o prospection-test --no-ai --signature "Marwan GOULIT - Audit de sites - 06 52 77 08 65" --delay 1 -v
echo.
echo Termine. Tu peux fermer cette fenetre.
pause
