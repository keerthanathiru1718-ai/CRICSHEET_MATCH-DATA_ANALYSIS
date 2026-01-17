@echo off
echo Starting setup... > script_debug.log
python setup_database.py >> script_debug.log 2>&1
echo Finished setup... >> script_debug.log
