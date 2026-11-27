n=int (input("m1="))
m=int(input("m2="))
o=int(input("m3="))
total=m+n+o
avg=total/3
print ("total marks=",total)
print("average=",avg)
if avg >= 80:
    print("grade =A")
elif avg >= 60:
    print("grade =B")    
    
elif avg >= 35:
    print("grade =c")    
else :
    print("fail")   