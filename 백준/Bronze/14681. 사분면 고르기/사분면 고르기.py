x = int(input())
y = int(input())

-1000<=x,y<=1000

if x>0 and y>0:
    print("1")
elif x<0 and y>0:
    print("2")
elif x<0 and y<0 :
    print("3")
else:
    print(4)