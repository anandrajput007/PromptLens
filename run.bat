@echo off

echo Checking uv installation...

where uv >nul 2>nul

if %errorlevel% neq 0 (
    echo Installing uv...
    pip install uv
)

echo Installing dependencies...

uv sync

echo Starting PromptLens...

uv run streamlit run ui/streamlit_app.py

pause