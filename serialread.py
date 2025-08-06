import serial
import time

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

ser = serial.Serial('COM3', 115200, timeout=4)
# time.sleep(5)
# print("going to read")
# print(ser.readline().decode(errors="ignore").strip())
initalize(ser)
i = 0
while True:
    received = ser.readline().decode(errors="ignore").strip()
    if len(received) > 0:
        i += 1
        print(f"{i}->{len(received)} chars -- {received[:3]}")
        #print(time.time())
        #ser.write("<ACK>\n".encode())
        #time.sleep(0.02)

#0.99 seconds for 397char - 2.5ms per char
#7.75 seconds for 950 char - 8ms per char