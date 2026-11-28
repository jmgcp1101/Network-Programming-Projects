ip1 = int(input("First number: "))
ip2 = int(input("Second number: "))
ip3 = int(input("Third number: "))
ip4 = int(input("Fourth number: "))

hb = int(input("Enter Host bits: "))
nb = 32
if hb > 30:
    print("Subnet is Reserved")
    

octet1 = format(ip1, "08b")
octet2 = format(ip2, "08b")
octet3 = format(ip3, "08b")
octet4 = format(ip4, "08b")

mask = format(256, "032b")
magic8 = 256 - (2**(hb*(hb+1)//2))
magic16 = 65536 - (2**(hb*(hb+1)//2))
magic24 = 16777216 - (2**(hb*(hb+1)//2))
wildcard = (2**hb) - 1
sub1 = 255
sub2 = 255
sub3 = 255
sub4 = 255


if hb <= 8:
    sub4 = magic8
    print(".".join([str(sub1), str(sub2), str(sub3), str(sub4)]))

elif hb > 8:
    if hb <= 16:
        sub3 = sub3 - 2**4
        sub4 = magic8
        print(".".join([str(sub1), str(sub2), str(sub3), str(sub4)]))




print("----------------Subnetting-----------------")
print(".".join([str(ip1), str(ip2), str(ip3), str(ip4)]))
print(".".join([octet1, octet2, octet3, octet4]))
print(".".join([str(ip1), str(ip2), str(ip3), str(ip3)]))


