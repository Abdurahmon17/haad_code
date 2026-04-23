#!/usr/bin/python3
#server.py

import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
host = socket.gethostname()
port = 8080

server.bind((host,port))
server.listen(2)
print("Server runing......")

while True:
    conn, address = server.accept()
    print("Bo'lanishlar %s tomonidan amalga oshirildi: " % str(address))
    msg = 'Clientga jonatildi' + "\r\n"
    conn.send(msg.encode('ascii'))
    conn.close()