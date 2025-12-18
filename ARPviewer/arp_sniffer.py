#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ARP 数据包嗅探器
用于捕获和解析网络中的 ARP 数据包
"""

import sys
import time
import logging
from datetime import datetime
from scapy.all import sniff, ARP, get_if_list, get_if_hwaddr
from scapy.layers.l2 import Ether
import colorama
from colorama import Fore, Style

# 确保控制台使用 UTF-8 编码
if sys.platform == "win32":
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
    sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')

# 初始化colorama用于彩色输出
colorama.init(autoreset=True)

class ARPSniffer:
    """ARP 数据包嗅探器类"""

    def __init__(self, interface=None, log_file="arp_log.txt"):
        """
        初始化 ARP 嗅探器

        Args:
            interface (str): 网络接口名称，如果为None则自动选择
            log_file (str): 日志文件路径
        """
        self.interface = interface or self._get_default_interface()
        self.log_file = log_file
        self.packet_count = 0

        # 设置日志记录
        self._setup_logging()

        print(f"{Fore.GREEN}ARP 嗅探器已启动{Style.RESET_ALL}")
        print(f"监听接口: {self.interface}")
        print(f"日志文件: {self.log_file}")
        print("-" * 80)

    def _get_default_interface(self):
        """获取默认网络接口"""
        interfaces = get_if_list()
        if not interfaces:
            raise RuntimeError("未找到可用的网络接口")

        # 尝试选择第一个非回环接口
        for iface in interfaces:
            if iface != 'lo' and not iface.startswith('Loopback'):
                return iface

        return interfaces[0]

    def _setup_logging(self):
        """设置日志记录"""
        # 设置日志记录，使用 UTF-8 编码
        logging.basicConfig(
            filename=self.log_file,
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S',
            encoding='utf-8' if sys.version_info >= (3, 9) else None
        )

        # 创建控制台处理器
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.INFO)
        formatter = logging.Formatter('%(asctime)s - %(message)s', datefmt='%H:%M:%S')
        console_handler.setFormatter(formatter)

        # 添加到根日志记录器
        logging.getLogger().addHandler(console_handler)

    def parse_arp_packet(self, packet):
        """
        解析 ARP 数据包

        Args:
            packet: Scapy 数据包对象
        """
        if not packet.haslayer(ARP):
            return None

        arp_layer = packet[ARP]
        ether_layer = packet[Ether] if packet.haslayer(Ether) else None

        # 解析 ARP 操作类型
        op_type = self._get_operation_type(arp_layer.op)

        # 构建解析结果
        arp_info = {
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S.%f'),
            'operation': op_type,
            'sender_mac': arp_layer.hwsrc,
            'sender_ip': arp_layer.psrc,
            'target_mac': arp_layer.hwdst,
            'target_ip': arp_layer.pdst,
            'hardware_type': arp_layer.hwtype,
            'protocol_type': arp_layer.ptype,
            'hardware_len': arp_layer.hwlen,
            'protocol_len': arp_layer.plen
        }

        return arp_info

    def _get_operation_type(self, op_code):
        """获取 ARP 操作类型描述"""
        operations = {
            1: "ARP 请求",
            2: "ARP 响应",
            3: "RARP 请求",
            4: "RARP 响应"
        }
        return operations.get(op_code, f"未知操作 ({op_code})")

    def format_display(self, arp_info):
        """
        格式化显示 ARP 信息

        Args:
            arp_info (dict): ARP 信息字典
        """
        op_color = Fore.GREEN if "请求" in arp_info['operation'] else Fore.BLUE

        display = f"""
{op_color}{arp_info['operation']}{Style.RESET_ALL}
发送者 MAC: {Fore.YELLOW}{arp_info['sender_mac']}{Style.RESET_ALL}
发送者 IP:  {Fore.CYAN}{arp_info['sender_ip']}{Style.RESET_ALL}
目标 MAC:   {Fore.YELLOW}{arp_info['target_mac']}{Style.RESET_ALL}
目标 IP:    {Fore.CYAN}{arp_info['target_ip']}{Style.RESET_ALL}
硬件类型:   {arp_info['hardware_type']}
协议类型:   0x{arp_info['protocol_type']:04x}
时间戳:     {arp_info['timestamp']}
{'-' * 50}
"""
        return display.strip()

    def log_packet(self, arp_info):
        """
        记录 ARP 数据包到日志

        Args:
            arp_info (dict): ARP 信息字典
        """
        # 使用英文记录日志，避免编码问题
        log_message = (
            f"{arp_info['operation']} | "
            f"Sender: {arp_info['sender_mac']} ({arp_info['sender_ip']}) | "
            f"Target: {arp_info['target_mac']} ({arp_info['target_ip']})"
        )

        logging.info(log_message)

    def packet_callback(self, packet):
        """
        数据包回调函数

        Args:
            packet: 捕获到的数据包
        """
        try:
            arp_info = self.parse_arp_packet(packet)
            if arp_info:
                self.packet_count += 1

                # 显示到控制台
                try:
                    display_text = self.format_display(arp_info)
                    print(display_text)
                    print()  # 空行
                except Exception as e:
                    print(f"Display error: {e}")
                    # 降级显示
                    print(f"ARP {arp_info['operation']}: {arp_info['sender_ip']} -> {arp_info['target_ip']}")

                # 记录到日志
                try:
                    self.log_packet(arp_info)
                except Exception as e:
                    print(f"Logging error: {e}")

        except Exception as e:
            # 防止单个数据包错误导致程序停止
            print(f"Packet processing error: {e}")
            return

    def start_sniffing(self, count=None, timeout=None):
        """
        开始嗅探 ARP 数据包

        Args:
            count (int): 捕获数据包数量限制，None表示无限
            timeout (int): 超时时间（秒），None表示无限
        """
        print(f"{Fore.GREEN}开始监听 ARP 数据包...{Style.RESET_ALL}")
        print("按 Ctrl+C 停止监听\n")

        try:
            # 开始嗅探
            sniff(
                iface=self.interface,
                prn=self.packet_callback,
                filter="arp",
                store=0,  # 不存储数据包以节省内存
                count=count,
                timeout=timeout
            )

        except KeyboardInterrupt:
            print(f"\n{Fore.YELLOW}用户中断监听{Style.RESET_ALL}")
        except Exception as e:
            print(f"{Fore.RED}发生错误: {e}{Style.RESET_ALL}")
        finally:
            print(f"\n{Fore.GREEN}监听结束，共捕获 {self.packet_count} 个 ARP 数据包{Style.RESET_ALL}")
            print(f"日志已保存到: {self.log_file}")

def main():
    """主函数"""
    import argparse

    parser = argparse.ArgumentParser(description="ARP 数据包嗅探器")
    parser.add_argument("-i", "--interface", help="指定网络接口")
    parser.add_argument("-l", "--logfile", default="arp_log.txt", help="日志文件路径")
    parser.add_argument("-c", "--count", type=int, help="捕获数据包数量")
    parser.add_argument("-t", "--timeout", type=int, help="监听超时时间（秒）")

    args = parser.parse_args()

    try:
        # 创建嗅探器实例
        sniffer = ARPSniffer(interface=args.interface, log_file=args.logfile)

        # 开始监听
        sniffer.start_sniffing(count=args.count, timeout=args.timeout)

    except PermissionError:
        print(f"{Fore.RED}权限错误: 需要管理员权限才能捕获网络数据包{Style.RESET_ALL}")
        print("请以管理员身份运行此程序")
        sys.exit(1)
    except Exception as e:
        print(f"{Fore.RED}初始化失败: {e}{Style.RESET_ALL}")
        sys.exit(1)

if __name__ == "__main__":
    main()
