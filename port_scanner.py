import socket
from datetime import datetime

TARGET_PORTS = {
    21: "FTP (Передача файлов)",
    22: "SSH (Удаленный доступ)",
    23: "Telnet (Небезопасный доступ)",
    25: "SMTP (Почта)",
    53: "DNS",
    80: "HTTP (Обычный Веб-сайт)",
    443: "HTTPS (Защищенный сайт)",
    3306: "MySQL (База данных)",
    3389: "RDP (Удаленный рабочий стол Windows)"
}

def scan_port(ip, port):
    """Эта функция пытается подключиться к конкретному порту"""
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)
    try:
        result = s.connect_ex((ip, port))
        if result == 0:
            return True  # Дверь открыта!
        else:
            return False # Дверь закрыта
    except Exception:
        return False
    finally:
        s.close() 

def main():
    print("=" * 55)
    print(" 🕵️‍♂️ GHOST NETWORK SCANNER v1.0 | RED TEAM TOOL")
    print("=" * 55)
    
    target = input("\n[?] Введите IP или домен для сканирования (например, google.com): ")
    
    try:
        target_ip = socket.gethostbyname(target)
    except socket.gaierror:
        print("[!] Ошибка: Невозможно найти этот адрес в сети.")
        return
    print("-" * 55)
    print(f"[*] Начинаю сканирование цели: {target_ip}")
    print(f"[*] Время начала: {datetime.now().strftime('%H:%M:%S')}")
    print("-" * 55)

    open_ports = 0
    

    for port, service in TARGET_PORTS.items():
        if scan_port(target_ip, port):
            print(f"[+] ПОРТ {port} ОТКРЫТ  =>  {service}")
            open_ports += 1
        else:
            print(f"[-] Порт {port} закрыт")
            
    print("-" * 55)
    print(f"[*] Сканирование завершено. Найдено открытых портов: {open_ports}")

if __name__ == "__main__":
    main()