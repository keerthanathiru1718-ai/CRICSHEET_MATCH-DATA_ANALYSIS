@echo off
echo --- Dependency Repair Start ---
set PYTHON_EXE="C:\Users\Thiru\AppData\Local\Programs\Python\Python314\python.exe"
%PYTHON_EXE% -m pip install --user --upgrade pip
%PYTHON_EXE% -m pip install --user matplotlib seaborn plotly mysql-connector-python pillow streamlit numpy
echo --- Verification ---
%PYTHON_EXE% -m pip list | findstr "matplotlib seaborn plotly"
%PYTHON_EXE% -c "import matplotlib; print('Matplotlib check: OK')"
echo --- Dependency Repair End ---
