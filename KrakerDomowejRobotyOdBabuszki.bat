@echo off
color A
set /p ip="AJPI: "
set /p user="Nazwa GNoja: "
set /p wordlist="Source Hasel jebanych(KL1/KL2): "

for /f %%a in (%wordlist%) do (
  echo %%a
)