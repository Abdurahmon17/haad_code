#!/usr/bin/python3
#client.py

import socket
import telnetlib

# def interact(socket):
#     t = telnetlib.Telnet()
#     t.sock = socket
#     t.interact()

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
host = socket.gethostname()
port = 8080

try:
    client.connect((host, port))
    msg = client.recv(1024)
    client.close()
    print(msg)
except:
    print("Serverda yoki client muammo bor!")
    exit(1)

# interact(client)