@echo off
chcp 65001 >nul
echo 网络接口检测工具
echo ==================
echo.

cd /d "%~dp0"

echo 检查 Python 环境...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ✗ Python 未找到，请先安装 Python
    echo 下载地址: https://www.python.org/downloads/
    echo 安装时请勾选 "Add Python to PATH"
    pause
    exit /b 1
)

echo.
echo 检测可用的网络接口...
echo.

python -c "
try:
    from scapy.all import get_if_list, get_if_hwaddr
    import socket
    import netifaces

    interfaces = get_if_list()
    print(f'发现 {len(interfaces)} 个网络接口:')
    print('=' * 50)

    for i, iface in enumerate(interfaces, 1):
        try:
            mac = get_if_hwaddr(iface)
            print(f'{i}. 接口名称: {iface}')
            print(f'   MAC 地址: {mac}')

            # 尝试获取 IP 地址
            try:
                import netifaces
                addrs = netifaces.ifaddresses(iface)
                if netifaces.AF_INET in addrs:
                    ip = addrs[netifaces.AF_INET][0]['addr']
                    print(f'   IP 地址:  {ip}')
                else:
                    print(f'   IP 地址:  无')
            except:
                print(f'   IP 地址:  无法获取')

            print()

        except Exception as e:
            print(f'{i}. 接口名称: {iface} (无法获取详细信息)')
            print()

    print('=' * 50)
    print('使用建议:')
    print('- 选择有 IP 地址的活动接口')
    print('- 有线网络通常名为 \"Ethernet\" 或 \"Local Area Connection\"')
    print('- 无线网络通常名为 \"Wi-Fi\" 或 \"Wireless Network Connection\"')
    print()
    print('启动嗅探器示例:')
    print('python arp_sniffer.py -i \"Ethernet\"')

except ImportError as e:
    print('✗ 缺少必要的依赖包，请运行 setup.bat')
    print(f'错误: {e}')
except Exception as e:
    print(f'✗ 检测失败: {e}')
    print('请确保 Npcap 已正确安装')
"

echo.
pause
