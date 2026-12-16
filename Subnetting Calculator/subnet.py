import msvcrt


def main():
    print("Subnetting Calculator")

    ip_address = input("Enter Network Address: ")
    ip1, ip2, ip3, ip4 = map(int, ip_address.split("."))

    hn = int(input("Enter Number of Hosts: "))
    sub1 = 255
    sub2 = 255
    sub3 = 255
    sub4 = 255

    if hn <= 5 :
        sub4 = 255 - (2**3 - 1)
        print("Subnet Mask is /29: {}.{}.{}.{}".format(sub1, sub2, sub3, sub4))
    elif hn <= 13 :
        sub4 = 255 - (2**4 - 1)
        print("Subnet Mask is /28: {}.{}.{}.{}".format(sub1, sub2, sub3, sub4))
    elif hn <= 29 :
        sub4 = 255 - (2**5 - 1)
        print("Subnet Mask is /27: {}.{}.{}.{}".format(sub1, sub2, sub3, sub4))
    elif hn <= 61 :
        sub4 = 255 - (2**6 - 1)
        print("Subnet Mask is /26: {}.{}.{}.{}".format(sub1, sub2, sub3, sub4))
    elif hn <= 125 :
        sub4 = 255 - (2**7 - 1)
        print("Subnet Mask is /25: {}.{}.{}.{}".format(sub1, sub2, sub3, sub4))
    elif hn <= 253 :
        sub4 = 0
        print("Subnet Mask is /24: {}.{}.{}.{}".format(sub1, sub2, sub3, sub4))
    elif hn <= 509 :
        sub3 = 255 - (2**2 - 1)
        sub4 = 0
        print("Subnet Mask is /23: {}.{}.{}.{}".format(sub1, sub2, sub3, sub4))
    elif hn <= 1021 :
        sub3 = 255 - (2**3 - 1)
        sub4 = 0
        print("Subnet Mask is /22: {}.{}.{}.{}".format(sub1, sub2, sub3, sub4))
    elif hn <= 2045 :
        sub3 = 255 - (2**4 - 1)
        sub4 = 0
        print("Subnet Mask is /21: {}.{}.{}.{}".format(sub1, sub2, sub3, sub4))
    elif hn <= 4093 :
        sub3 = 255 - (2**5 - 1)
        sub4 = 0
        print("Subnet Mask is /20: {}.{}.{}.{}".format(sub1, sub2, sub3, sub4))
    elif hn <= 8190 :
        sub3 = 255 - (2**6 - 1)
        sub4 = 0
        print("Subnet Mask is /19: {}.{}.{}.{}".format(sub1, sub2, sub3, sub4))
    elif hn <= 16382 :
        sub3 = 255 - (2**7 - 1)
        sub4 = 0
        print("Subnet Mask is /18: {}.{}.{}.{}".format(sub1, sub2, sub3, sub4))
    elif hn <= 32766 :
        sub2 = 255 - (2**1 - 1)
        sub3 = 0
        sub4 = 0
        print("Subnet Mask is /17: {}.{}.{}.{}".format(sub1, sub2, sub3, sub4))
    elif hn <= 65534 :
        sub2 = 255 - (2**2 - 1)
        sub3 = 0
        sub4 = 0
        print("Subnet Mask is /16: {}.{}.{}.{}".format(sub1, sub2, sub3, sub4))
    elif hn <= 131070 :
        sub2 = 255 - (2**3 - 1)
        sub3 = 0
        sub4 = 0
        print("Subnet Mask is /15: {}.{}.{}.{}".format(sub1, sub2, sub3, sub4))
    elif hn <= 262142 :
        sub2 = 255 - (2**4 - 1)
        sub3 = 0
        sub4 = 0
        print("Subnet Mask is /14: {}.{}.{}.{}".format(sub1, sub2, sub3, sub4))
    elif hn <= 524286 :
        sub2 = 255 - (2**5 - 1)
        sub3 = 0
        sub4 = 0
        print("Subnet Mask is /13: {}.{}.{}.{}".format(sub1, sub2, sub3, sub4))
    elif hn <= 1048574 :
        sub2 = 255 - (2**6 - 1)
        sub3 = 0
        sub4 = 0
        print("Subnet Mask is /12: {}.{}.{}.{}".format(sub1, sub2, sub3, sub4))
    elif hn <= 2097150 :
        sub2 = 255 - (2**7 - 1)
        sub3 = 0
        sub4 = 0
        print("Subnet Mask is /11: {}.{}.{}.{}".format(sub1, sub2, sub3, sub4))
    elif hn <= 4194302 :
        sub1 = 255 - (2**1 - 1)
        sub2 = 0
        sub3 = 0
        sub4 = 0
        print("Subnet Mask is /10: {}.{}.{}.{}".format(sub1, sub2, sub3, sub4))
    elif hn <= 8388606 :
        sub1 = 255 - (2**2 - 1)
        sub2 = 0
        sub3 = 0
        sub4 = 0
        print("Subnet Mask is /9: {}.{}.{}.{}".format(sub1, sub2, sub3, sub4))
    elif hn <= 16777214 :
        sub1 = 255 - (2**3 - 1)
        sub2 = 0
        sub3 = 0
        sub4 = 0
        print("Subnet Mask is /8: {}.{}.{}.{}".format(sub1, sub2, sub3, sub4))
    elif hn <= 33554430 :
        sub1 = 255 - (2**4 - 1)
        sub2 = 0
        sub3 = 0
        sub4 = 0
        print("Subnet Mask is /7: {}.{}.{}.{}".format(sub1, sub2, sub3, sub4))
    elif hn <= 67108862 :
        sub1 = 255 - (2**5 - 1)
        sub2 = 0
        sub3 = 0
        sub4 = 0
        print("Subnet Mask is /6: {}.{}.{}.{}".format(sub1, sub2, sub3, sub4))
    elif hn <= 134217726 :
        sub1 = 255 - (2**6 - 1)
        sub2 = 0
        sub3 = 0
        sub4 = 0
        print("Subnet Mask is /5: {}.{}.{}.{}".format(sub1, sub2, sub3, sub4))
    elif hn <= 268435454 :
        sub1 = 255 - (2**7 - 1)
        sub2 = 0
        sub3 = 0
        sub4 = 0
        print("Subnet Mask is /4: {}.{}.{}.{}".format(sub1, sub2, sub3, sub4))
    elif hn <= 536870910 :
        sub1 = 255 - (2**8 - 1)
        sub2 = 0
        sub3 = 0
        sub4 = 0
        print("Subnet Mask is /3: {}.{}.{}.{}".format(sub1, sub2, sub3, sub4))

    network = [ip1 & sub1, ip2 & sub2, ip3 & sub3, ip4 & sub4]
    gateway = [network[0], network[1], network[2], network[3] +1]
    if gateway[3] > 255:
        gateway[3] = 0
        gateway[2] += 1
        if gateway[2] > 255:
            gateway[2] = 0
            gateway[1] += 1
            if gateway[1] > 255:
                gateway[1] = 0
                gateway[0] += 1
    broadcast = [network[0] | (255 - sub1), network[1] | (255 - sub2), network[2] | (255 - sub3), network[3] | (255 - sub4)]
    hosts = (broadcast[3] - gateway[3]) - 1

    print()
    print("----------------Subnetting-----------------")
    print("Network Address: {}.{}.{}.{}".format(network[0], network[1], network[2], network[3]))
    print("Broadcast Address: {}.{}.{}.{}".format(broadcast[0], broadcast[1], broadcast[2], broadcast[3]))
    print("Gateway Address: {}.{}.{}.{}".format(gateway[0], gateway[1], gateway[2], gateway[3]))
    print("Number of Usable IP Addresses: {}".format(hosts))
    print("Usable IP Address Range: {}.{}.{}.{} - {}.{}.{}.{}".format(gateway[0], gateway[1], gateway[2], gateway[3] + 1, broadcast[0], broadcast[1], broadcast[2], broadcast[3]-1))

while True:
    main()

    print("\nPress ENTER to restart or ESC to exit...", end="", flush=True)

    while True:
        key = msvcrt.getch()

        if key == b'\r':
            print("\n")
            break

        elif key == b'\x1b':
            print("\nExiting Subnet Calculator...")
            raise SystemExit