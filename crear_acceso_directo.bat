@echo off
powershell -NoProfile -Command "$w=New-Object -COM WScript.Shell; $s=$w.CreateShortcut((Join-Path $w.SpecialFolders('Desktop') 'Pagos Automaticos.lnk')); $s.TargetPath='%~dp0dist\PagosAutomaticos\PagosAutomaticos.exe'; $s.WorkingDirectory='%~dp0dist\PagosAutomaticos'; $s.Save()"
echo Acceso directo creado en el escritorio.
pause
