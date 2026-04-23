#!/usr/bin/python3
#port_skaner.py

import socket
import time

startTime = time.time()

target = input("Iltimos target uchun IP ni kiriting: ")
target_ip = socket.gethostbyname(target)
print(f"Skanet ishga tushirildi: {target_ip}")

for i in range(1, 1000):
    scaner = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    conn = scaner.connect_ex((target_ip, i))
    if (conn == 0):
        print("Shu %d port ochiq"% (i) )
    scaner.close()

endTime = time.time()
totalTime = endTime - startTime
print("Shuncha: %s vaqt keti"% (totalTime))