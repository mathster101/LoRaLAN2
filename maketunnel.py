import struct
from fcntl import ioctl
import select
import argparse
import time
import serial
import base64

def openTun(tunName):
    #huge thanks to https://jvns.ca/blog/2022/09/06/send-network-packets-python-tun-tap/
    tun = open("/dev/net/tun", "r+b", buffering=0)
    LINUX_IFF_TUN = 0x0001
    LINUX_IFF_NO_PI = 0x1000
    LINUX_TUNSETIFF = 0x400454CA
    flags = LINUX_IFF_TUN | LINUX_IFF_NO_PI
    ifs = struct.pack("16sH22s", tunName, flags, b"")
    ioctl(tun, LINUX_TUNSETIFF, ifs)
    print(f"{tunName} device initialized")
    return tun

def sendAT(command, serial):
    resp = ""
    trials = 0
    while len(resp) == 0:
        trials += 1
        serial.write(command.encode())
        time.sleep(0.1)
        resp = serial.read_all().decode(errors='ignore')
    #print("output = ",resp.strip())
    #print("----------------")

def initalize(serial):
    time.sleep(0.5)
    sendAT("+++\r\n", serial)
    sendAT("AT+BW=1\r\n", serial)
    sendAT("AT+MODE=2\r\n", serial)
    sendAT("AT+EXIT\r\n", serial)
    print(f"{serial.name} initialized")



if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="send IP packets over LoRa")
    parser.add_argument("tundevice", help="tun device")
    parser.add_argument("devicepath", help="Device path (e.g., /dev/ttyUSB0)")
    args = parser.parse_args()

    tun = openTun(args.tundevice.encode())
    ser = serial.Serial(str(args.devicepath).strip(), 115200, timeout=4)
    initalize(ser)

    while True:
        inputs = [tun, ser]
        rlist, _, _ = select.select(inputs, [], [], 1)
        for fd in rlist:
            if fd == tun:
                try:
                    data = tun.read(2000)
                    print(f"{len(data)} bytes from TUN")
                    encoded_data = b'\xFF\xFF\x12' + base64.b64encode(data) + b'\n'
                    ser.write(encoded_data)
                    time.sleep(len(encoded_data) * 0.005)
                except:
                    pass
            if fd == ser:
                try:
                    data  = ser.read_until(b'\n').decode(errors="ignore").strip()
                    decoded_data = base64.b64decode(data)
                    print(f"{len(data)} bytes from Serial")
                    tun.write(decoded_data)
                except:
                    pass
    

# while True:
#     inputs = [tun, tcp.sock]
#     outputs = []
#     inputs,outputs,errs = select.select(inputs, outputs, inputs)
#     for fd in inputs:
#         if fd == tun:
#             data = tun.read(2000)
#             print(len(data), "from tun")
#             tcp.send_data(data)
#             print("sent")
#         if fd == tcp.sock:
#             data = tcp.receive_data()
#             print(len(data), "from tcp")
#             tun.write(data)