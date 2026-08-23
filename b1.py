print("Hello from vs code & github")
print("chào bạn tôi là nguyen")
def tinhtong(a):
    t=0
    i=0
    while(i<len(a)):
        t+=a[i]
        i+=1
    return t
a=[1,2,3,4,5,6]
print(tinhtong(a))