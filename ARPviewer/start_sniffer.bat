@echo off
chcp 65001 >nul
echo ARP 嗅探器快速启动器
echo ======================
echo.

cd /d "%~dp0"

echo 检查管理员权限...
net session >nul 2>&1
if %errorLevel% == 0 (
    echo ✓ 已获得管理员权限
) else (
    echo ! 需要管理员权限，正在请求...
    powershell -Command "Start-Process '%~f0' -Verb RunAs"
    exit
)

echo.
echo 启动 ARP 嗅探器...
python arp_sniffer.py

echo.
pause
