import serial
import time
import numpy as np
import matplotlib.pyplot as plt

def sendAT(command, serial):
    resp = ""
    trials = 0
    while len(resp) == 0:
        trials += 1
        serial.write(command.encode())
        time.sleep(0.3)
        resp = serial.read_all().decode(errors='ignore')
    print("output = ",resp.strip())
    #print("----------------")

def initalize(serial):
    sendAT("+++\r\n", serial)
    sendAT("AT+BW=1\r\n", serial)
    sendAT("AT+EXIT\r\n", serial)
    print(f"{serial.name} initialized")

    
    
    
def quantize(text):
    l = len(text)
    if l < 240:
        diff = 240 - l
    elif l < 480:
        diff = 480 - l
    elif l < 710: 
        diff = 710 - l
    elif l < 800:
        diff = 800 - l
    else:
        diff = 0
    return "o"*diff + text


def quantize2(text):
    PACKETVAL = 50
    l = len(text)
    newlen = (int(l/PACKETVAL) + 1) * PACKETVAL
    diff = newlen - l
    return "o"*diff + text
    
def timeoutfix(text):
    l = len(text)
    diff = 0
    if l > 450 and l < 550:
        diff = 550 - l - 1
    return "o"*diff + text

START = 1
END = 801
INTERVAL = 10

if __name__ == '__main__':
    ser1 = serial.Serial('COM3', 115200, timeout=4)
    ser2 = serial.Serial('COM5', 115200, timeout=4)

    initalize(ser1)
    initalize(ser2)
    
    times = []
    timeperchar = []
    charrange = range(START, END, INTERVAL)
    for chars in charrange:
        text = "".join(['f'] * chars) + "\n"
        text = quantize2(text)
        text = timeoutfix(text)
        ser1.write(text.encode())
        start = time.time()
        mlem = ser2.readline().decode(errors="ignore")
        received = mlem.strip()
        end = time.time()
        
        delta = end - start
        times.append(delta)
        timeperchar.append(delta / chars)
        print(chars, len(received))
        time.sleep(1)
    
    ser1.close()
    ser2.close()
    
    #cheeky fix
    times[0] = times[1]
    #####
    bps = [8 / x for x in timeperchar]
    plt.plot( np.array(charrange), np.array(times) )
    plt.plot(np.array(charrange), np.array(bps))
