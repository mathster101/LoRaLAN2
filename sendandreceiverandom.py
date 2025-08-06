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
    sendAT("AT+BW=1\r\n", serial)
    sendAT("AT+EXIT\r\n", serial)
    print(f"{serial.name} initialized")

serialname = sys.argv[1]
if serialname == " ":
    print("no serial provided")
    quit()

if __name__ == '__main__':
    
    ser = serial.Serial(str(serialname).strip(), 115200, timeout=4)
    ser.flush()
    initalize(ser)
    while True:
        rlist, _, _ = select.select([ser], [], [], 0.05)
        if rlist:
            data  = ser.readline().decode(errors="ignore").strip()
            print(f"received = {len(data)} {data[:2]}")
            #print(time.time())
        if randint(1,100) > 20:
            #text = "m" * choice([50,250,550]) + '\n'
            text = "m" * choice(range(50, 650, 50)) + '\n'
            text = "m" * 959 + '\n'
            text = "m" * 95 + '\n'
            ser.write(text.encode())
            print(f"sent {len(text)}")
            time.sleep(len(text) * 0.008)