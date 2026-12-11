#port_check.py
import socket

host = "127.0.0.1"  #this means your own computer
ports = [22,80,443,8000]

for port in ports:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    result = s.connect_ex((host,port))
    if result == 0:
        print("Port", port, "is OPEN")
    else:
        print("Port", port, "is closed")
    s.close()
