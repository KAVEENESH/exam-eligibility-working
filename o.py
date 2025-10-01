a=int(input("no.of working days"))
b=int(input("no.of days attended"))
c=(b/a)*100
if c<75:
    print("You are not Eligible you have ",c,"%")
else:
    print("You are Eligible you have ",c,"%")