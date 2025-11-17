n=int(input())
for i in range(n):
    a=input()
    count=0
    b=a[::-1]
    if b==a:
        count=count+1
    print(count)