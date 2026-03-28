#!/usr/bin/env python3
"""wake_on_lan - Send WoL magic packets."""
import argparse, socket, struct, sys, re

def send_wol(mac, broadcast="255.255.255.255", port=9):
    mac = mac.replace(":", "").replace("-", "").replace(".", "")
    if len(mac) != 12 or not all(c in "0123456789abcdefABCDEF" for c in mac):
        print(f"Invalid MAC: {mac}"); return False
    mac_bytes = bytes.fromhex(mac)
    magic = b"\xff" * 6 + mac_bytes * 16
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
    s.sendto(magic, (broadcast, port))
    s.close()
    print(f"WoL packet sent to {':'.join(mac[i:i+2] for i in range(0,12,2))}")
    return True

def main():
    p = argparse.ArgumentParser(description="Wake-on-LAN")
    p.add_argument("mac", help="MAC address (xx:xx:xx:xx:xx:xx)")
    p.add_argument("-b","--broadcast",default="255.255.255.255")
    p.add_argument("-p","--port",type=int,default=9)
    a = p.parse_args()
    send_wol(a.mac, a.broadcast, a.port)

if __name__ == "__main__": main()
