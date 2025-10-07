@echo off
:: Exit if embedded python is not found
if not exist ..\..\..\python_embeded\python.exe (
    echo Embedded python folder not found.
    echo Please check you placed this respitory in correct folder you should run it from ./ComfyUI/custom_nodes/ComfyUI-DeepExtractV2/
    pause
    exit /b 1
)

python -m venv venv

call venv\Scripts\activate

:: Install the packages
venv\Scripts\python.exe setup.py
@pause
