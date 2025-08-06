import serial
import time
import random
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



ser = serial.Serial('/dev/ttyACM0', 115200, timeout = 4)
time.sleep(2)
initalize(ser)
i = 0
while True:
    i += 1
    start = time.time()
    #text = "hello this is mathew\n
    text = "m" * random.randint(5,750) + 'l\n'
    text = str(i)+text
    text = (160 - 1) * "m" + '\n'
    ser.write(text.encode())
    print(f"{i}th packet sent len={len(text)}")
    #print(time.time())
    #time.sleep(1)
    time.sleep(len(text) * 0.008)
    #ack = ser.readline().decode(errors="ignore").strip()
    end = time.time()
    #print(ack)
    #print(f"{end - start}s to ack\n------------")
    
