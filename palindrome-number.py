x=-121
x=str(x)
s=""
for i in x[::-1]:
    s=s+i
if s==x:
    print("True")

else:
    print("False")