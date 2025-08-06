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

ser = serial.Serial('/dev/ttyACM1', 115200, timeout=4)

initalize(ser)
while True:
    rlist, _, _ = select.select([ser], [], [], 0.02)
    if rlist:
        data  = ser.read_until(b'\n')
        if len(data) == 1:
            continue
        print(f"received {len(data)} ---> {time.time()}")
        #print(time.time())