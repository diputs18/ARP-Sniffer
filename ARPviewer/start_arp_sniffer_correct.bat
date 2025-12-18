@echo off
chcp 65001 >nul
echo ARP 嗅探器 - 正确配置启动脚本
echo ================================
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
echo 使用正确的 WLAN 接口和网关配置
echo.
echo 按 Ctrl+C 停止监听
echo.

python arp_sniffer.py -i "\Device\NPF_{C7CB8D5E-7654-4792-8EF8-9234784F96C1}" -l "arp_log_clean.txt"

echo.
pause
