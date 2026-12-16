@echo off
cd /d "%~dp0"
echo Starting AYAT Personal Intelligence Dashboard...
uv run python -m ayat start
pause
