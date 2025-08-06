import serial
import time
import select
import sys
from random import randint
from random import choice

def sendAT(command, serial):
    resp = ""
    trials = 0
    while len(resp) == 0:
        trials += 1
        serial.write(command.encode())
        time.sleep(0.1)
        resp = serial.read_all().decode(errors='ignore')
    print("output = ",resp.strip())
    print("----------------")

def initalize(serial):
    sendAT("+++\r\n", serial)
    sendAT("AT+BW=2\r\n", serial)
    sendAT("AT+MODE=2\r\n", serial)
    sendAT("AT+EXIT\r\n", serial)
    print(f"{serial.name} initialized")

ser = serial.Serial('/dev/ttyACM0', 115200, timeout = 4)
initalize(ser)
time.sleep(2)
while True:
    data = b'\xFF\xFF\x12' + 150*"m".encode() + b'\n' * 3
    ser.write(data)
    print(f"wrote {len(data)} ---> {time.time()}")
    #time.sleep(len(data) * 0.005)
    time.sleep(len(data) * 0.0009)
    #time.sleep(5)
