
from scapy.all import IP, ICMP, send

# Define the spoofed source and victim addresses
spoofed_ip = "192.168.64.99"
victim_ip = "192.168.64.20"

# Construct the spoofed ICMP Echo Request
pkt = IP(src=spoofed_ip, dst=victim_ip) / ICMP(type=8, code=0)

print("Spoofed ICMP Packet:")
pkt.show()

# Send the packet
send(pkt, verbose=True)

