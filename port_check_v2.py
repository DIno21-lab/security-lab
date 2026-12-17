#port_check.py
import socket

host = "127.0.0.1"  #this means your own computer

start = int(input("Start port: "))
end = int(input("End port: "))

open_count = 0

for port in range(start, end + 1):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    result = s.connect_ex((host,port))
    if result == 0:
        print("Port", port, "is OPEN")
        open_count += 1
    s.close()

print("Found", open_count, "open ports")
