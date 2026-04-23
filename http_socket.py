#!/usr/bin/python3
#http_socket.py

import socket

r_host = "haad.ai"
r_port = 80

request = "GET / HTTP/1.1\r\nHost: haad.ai\r\n\r\n"

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((r_host,r_port))
client.send(request.encode())

response = client.recv(4096)
print(response.decode())