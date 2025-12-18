# Windows ARP 嗅探器完整使用指南

## 📋 前置要求

### 系统要求
- Windows 7/8/10/11 (64位)
- 管理员权限
- 网络连接

### 所需软件
1. **Python 3.6+**
2. **Npcap** (网络数据包捕获驱动)

---

## 🚀 完整安装步骤

### 步骤 1: 安装 Python

1. **下载 Python**
   - 访问官网：https://www.python.org/downloads/
   - 下载最新的 Python 3.x 版本（推荐 3.8+）

2. **安装 Python**
   - 双击运行下载的安装程序
   - **重要**：在安装向导中必须勾选：
     - ✅ `Add Python 3.x to PATH`
     - ✅ `Install launcher for all users`
   - 其余选项保持默认，点击 "Install Now"

3. **验证安装**
   - 按 `Win + R`，输入 `cmd`，回车
   - 在命令提示符中输入：
     ```cmd
     python --version
     ```
   - 应该显示类似 `Python 3.10.0` 的版本信息

---

### 步骤 2: 安装 Npcap

Npcap 是 Windows 上的网络数据包捕获驱动，没有它无法监听网络数据包。

1. **下载 Npcap**
   - 访问：https://nmap.org/npcap/
   - 下载最新的 Npcap 安装程序（通常是 `npcap-x.x.x.exe`）

2. **安装 Npcap**
   - 双击运行安装程序
   - **重要设置**：
     - ✅ 勾选 `Install Npcap in WinPcap API-compatible Mode`
     - ✅ 其他选项保持默认
   - 安装过程中可能会显示安全警告，点击"仍然安装"

3. **验证安装**
   - 重新启动计算机（推荐）
   - 或者在命令提示符中输入：
     ```cmd
     npcap -v
     ```
   - 如果显示版本信息则安装成功

---

### 步骤 3: 下载项目文件

您的项目文件已经位于 `C:\Users\Yu\Desktop\Projectfiles\ARPviewer\`

如果需要重新下载，请确保包含以下文件：
- `arp_sniffer.py` (主程序)
- `requirements.txt` (依赖列表)
- `setup.bat` (自动安装脚本)
- `test_dependencies.py` (测试脚本)
- `README.md` (说明文档)

---

### 步骤 4: 自动环境配置

1. **以管理员身份运行 setup.bat**
   - 右键点击 `setup.bat` 文件
   - 选择 "以管理员身份运行"
   - 脚本会自动检查和安装所有依赖

2. **脚本执行过程**
   ```
   ARP 嗅探器环境设置脚本
   ====================================

   步骤 1: 检查 Python 是否已安装...
   ✓ Python 已安装

   步骤 2: 安装 Python 依赖包...
   ✓ 依赖包安装成功

   步骤 3: 检查 Npcap 是否已安装...
   ✓ Npcap 已安装

   步骤 4: 运行测试...
   ✓ 所有测试通过

   ====================================
   环境设置完成！
   ```

---

## 🎯 使用 ARP 嗅探器

### 基本使用

1. **打开管理员命令提示符**
   - 按 `Win + X`，选择 "Windows PowerShell (管理员)" 或 "命令提示符 (管理员)"
   - 或者：右键开始菜单 → "命令提示符 (管理员)"

2. **切换到项目目录**
   ```cmd
   cd C:\Users\Yu\Desktop\Projectfiles\ARPviewer
   ```

3. **运行程序**
   ```cmd
   python arp_sniffer.py
   ```

### 程序启动界面

成功启动后，您会看到：
```
ARP 嗅探器已启动
监听接口: Ethernet
日志文件: arp_log.txt
--------------------------------------------------------------------------------

开始监听 ARP 数据包...
按 Ctrl+C 停止监听
```

---

## ⚙️ 高级使用选项

### 查看可用网络接口

```cmd
python -c "from scapy.all import get_if_list; print('\n'.join(get_if_list()))"
```

常见接口名称：
- `Ethernet` - 有线网络
- `Wi-Fi` - 无线网络
- `Local Area Connection` - 本地连接

### 指定网络接口

```cmd
python arp_sniffer.py -i "Ethernet"
```

### 自定义日志文件

```cmd
python arp_sniffer.py -l "my_arp_log.txt"
```

### 限制捕获数量

```cmd
python arp_sniffer.py -c 10
```

### 设置监听时间

```cmd
python arp_sniffer.py -t 60
```

### 组合使用

```cmd
python arp_sniffer.py -i "Ethernet" -l "network_log.txt" -c 20 -t 300
```

---

## 📊 输出结果说明

### 控制台输出示例

```
ARP 请求
发送者 MAC: 00:11:22:33:44:55
发送者 IP:  192.168.1.100
目标 MAC:   00:00:00:00:00:00
目标 IP:    192.168.1.1
硬件类型:   1
协议类型:   0x0800
时间戳:     2024-01-15 14:30:25.123456
--------------------------------------------------
```

### 日志文件内容

日志文件 `arp_log.txt` 包含：
```
2024-01-15 14:30:25,123 - INFO - ARP 请求 | 发送者: 00:11:22:33:44:55 (192.168.1.100) | 目标: 00:00:00:00:00:00 (192.168.1.1)
```

---

## 🛠️ 故障排除

### 问题 1: "python 不是内部或外部命令"

**原因**：Python 未添加到 PATH 环境变量

**解决方法**：
1. 重新安装 Python，确保勾选 "Add Python to PATH"
2. 或手动添加 Python 到 PATH：
   - 右键"此电脑" → "属性" → "高级系统设置"
   - "环境变量" → "系统变量" → 找到 "Path" → "编辑"
   - 添加 Python 安装路径（如 `C:\Python310\` 和 `C:\Python310\Scripts\`）

### 问题 2: "权限错误: 需要管理员权限"

**解决方法**：
- 确保以管理员身份运行命令提示符
- 右键开始菜单 → "命令提示符 (管理员)"

### 问题 3: "未找到可用网络接口"

**原因**：Npcap 未正确安装或未重启

**解决方法**：
1. 重新安装 Npcap
2. 重启计算机
3. 检查杀毒软件是否阻止了 Npcap

### 问题 4: "依赖包安装失败"

**解决方法**：
```cmd
pip install --upgrade pip
pip install scapy colorama
```

### 问题 5: 程序运行但不显示数据包

**可能原因**：
- 选择了错误的网络接口
- 网络不活跃（没有 ARP 通信）
- 防火墙阻止了数据包

**解决方法**：
1. 尝试切换网络接口
2. 在浏览器中访问其他网站以产生 ARP 通信
3. 检查防火墙设置

---

## 🔧 手动验证安装

### 测试 Python 环境

```cmd
python --version
pip --version
```

### 测试依赖包

```cmd
python -c "import scapy.all; print('Scapy OK')"
python -c "import colorama; print('Colorama OK')"
```

### 测试网络接口

```cmd
python -c "from scapy.all import get_if_list; print('Available interfaces:'); [print(f'  - {iface}') for iface in get_if_list()]"
```

### 测试 ARP 功能

```cmd
python test_dependencies.py
```

---

## 📝 使用技巧

1. **选择合适的接口**：优先选择正在使用的网络连接（如 Wi-Fi 或 Ethernet）

2. **观察 ARP 通信**：
   - ARP 请求通常在网络扫描或新设备连接时出现
   - ARP 响应通常紧跟在请求之后
   - 在局域网中可以观察到大量的 ARP 通信

3. **日志管理**：
   - 日志文件会不断增长，定期清理
   - 可以使用不同的日志文件名进行分类记录

4. **安全注意**：
   - ARP 嗅探是合法的网络分析工具
   - 请勿用于未经授权的网络监控
   - 仅在自己的网络或获得许可的网络中使用

---

## 🎯 快速启动脚本

创建 `start_sniffer.bat` 文件：

```bat
@echo off
cd /d C:\Users\Yu\Desktop\Projectfiles\ARPviewer
powershell -Command "Start-Process cmd -ArgumentList '/k python arp_sniffer.py' -Verb RunAs"
```

双击此文件即可快速启动程序（会自动请求管理员权限）。

---

## 📞 获取帮助

如果仍然遇到问题：

1. 运行测试脚本：`python test_dependencies.py`
2. 查看错误信息
3. 检查上述故障排除部分
4. 确保所有步骤都正确完成

祝您使用愉快！🚀
