s = int(input())
    
if s%4 == 0 and s%100 != 0 or s%400 == 0:
    print("1")
elif s%100 == 0 and s%400 != 0 :
    print("0")
else:
    print("0")