## LoRALAN2
Project that allows IP connections over [these](https://www.waveshare.com/usb-to-lora.htm) inexpensive LoRa serial modules [https://www.waveshare.com/wiki/USB-TO-LoRa-xF]

To run - 
 1. run the commands in tunUp.sh (use different ip but same subnet on both sides)
 2. python3 maketunnel.py <tun_interface_name> <serial_interface>
	eg - python3 maketunnel.py tun0 /dev/ttyACM0 on device 1 and python3 maketunnel.py tun1 /dev/ttyACM1 on device 2
3. Play around with MTU size to see what fits your application best (sudo ip link set dev tun0 mtu 1500)

P.S.
I highly advise **against** using fast TCP connections over this interface - Its really slow. Try to stick to single UDP packets or well-spaced TCP messages! 

Also, malformed packets simply cause an exception message to be printed to the console - could add CRC checks to avoid that.