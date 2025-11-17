# Write a program to input T strings (S) from user and print count of vowels and consonants in it.
def VowOrNot(b):
    vow=0
    con=0
    check="aeiouAEIOU"
    for i in range(len(b)):
        if b[i] in check:
            vow=vow+1
        else:
            con=con+1
    print(vow,end=" ")
    print(con)
a=int(input())
for i in range(a):
    b=input()
    VowOrNot(b)