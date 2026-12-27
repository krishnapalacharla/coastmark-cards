@echo off
cd /d "%~dp0public"
echo Coastmark contact: http://127.0.0.1:8769/contact/
echo Coastmark rates:   http://127.0.0.1:8769/rates/
echo Keep this window open while reviewing. Press Ctrl+C to stop.
start "" "http://127.0.0.1:8769/contact/"
py -3 -m http.server 8769 --bind 127.0.0.1
pause

