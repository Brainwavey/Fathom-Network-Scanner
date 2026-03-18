import socket
class PortScanner:
    def __init__(self,target_ip):
        self.ip = target_ip
    def scan_port(self):
        ports = [21,22,80,443,8080]
        print(f'Fathom Os commencing scan on: {self.ip}')
        for port in ports:
            sock= socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(2)
            result= sock.connect_ex((self.ip, port))
            if result == 0:
                print(f'[+] ALERT port: {port} is opened')
            else:
                print(f'[-] port {port} is closed')
            sock.close()
target= input('enter the ip address: ')
scanner= PortScanner(target)
scanner.scan_port()