import serial
import time
import select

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

ser = serial.Serial('/dev/ttyACM0', 115200, timeout=4)
ser.flush()
# time.sleep(5)
# print("going to read")
# print(ser.readline().decode(errors="ignore").strip())
initalize(ser)
while True:
    rlist, _, _ = select.select([ser], [], [], 0.01)
    if rlist:
        data  = ser.readline().decode(errors="ignore").strip()
        print(f"received {len(data)} {data[:3]}")
        #print(time.time())
