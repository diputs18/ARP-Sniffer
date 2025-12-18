@echo off
chcp 65001 >nul
echo ARP 嗅探器环境设置脚本
echo ====================================
echo.

echo 步骤 1: 检查 Python 是否已安装...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ✗ 未检测到 Python，请先安装 Python 3.6+
    echo 下载地址: https://www.python.org/downloads/
    echo 安装时请勾选 "Add Python to PATH"
    pause
    exit /b 1
) else (
    echo ✓ Python 已安装
)

echo.
echo 步骤 2: 安装 Python 依赖包...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ✗ 依赖包安装失败
    pause
    exit /b 1
) else (
    echo ✓ 依赖包安装成功
)

echo.
echo 步骤 3: 检查 Npcap 是否已安装...
npcap -v >nul 2>&1
if %errorlevel% neq 0 (
    echo ! Npcap 未安装或未正确配置
    echo 请下载并安装 Npcap: https://nmap.org/npcap/
    echo 安装时请勾选 "Install Npcap in WinPcap API-compatible Mode"
    echo.
    echo 安装完成后，请重新启动计算机，然后再次运行此脚本
    pause
    exit /b 1
) else (
    echo ✓ Npcap 已安装
)

echo.
echo 步骤 4: 运行测试...
python test_dependencies.py
if %errorlevel% neq 0 (
    echo ✗ 测试失败，请检查上述步骤
    pause
    exit /b 1
) else (
    echo ✓ 所有测试通过
)

echo.
echo ====================================
echo 环境设置完成！
echo.
echo 使用方法:
echo 1. 以管理员身份打开命令提示符
echo 2. 切换到项目目录
echo 3. 运行: python arp_sniffer.py
echo.
echo 可选参数:
echo   -i 接口名    指定网络接口
echo   -l 日志文件   指定日志文件路径
echo   -c 数量      限制捕获数据包数量
echo   -t 秒数      设置监听超时时间
echo.
echo 额外工具:
echo - start_sniffer.bat    快速启动程序
echo - check_interfaces.bat  检测网络接口
echo.
pause
