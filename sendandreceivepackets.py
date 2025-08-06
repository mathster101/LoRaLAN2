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

serialname = sys.argv[1]
if serialname == " ":
    print("no serial provided")
    quit()

if __name__ == '__main__':
    ser = serial.Serial(str(serialname).strip(), 115200, timeout=4)
    ser.flush()
    initalize(ser)
    time.sleep(randint(1,3))
    while True:
        rlist, _, _ = select.select([ser], [], [], 0.2)
        if rlist:
            data  = ser.read_until(b'\n').decode(errors="ignore").strip()
            if len(data) == 0:
                continue
            print(f"received = {len(data)} {data[:2]}")
            #print(time.time())
        if randint(1,100) > 0:
            data = b'\xFF\xFF\x12' + 550*"m".encode() + b'\n' * 30
            #data = b'\xFF\xFF\x12' + ("m" * choice(range(150, 650, 50))).encode() + b'\n'*3
            ser.write(data)
            delay = 0.002
            print(f"wrote {len(data)} del = {len(data) * delay}s")
            #print(time.time())
            time.sleep(len(data) * delay)