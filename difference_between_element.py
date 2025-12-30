num = [1,10,11,12]
number = 0
string = ""
sum=0

for i in num:
    g=str(i)
    string=string+g

for j in string:
    int_number = int(j)
    number=number+int_number

for s in num:
    sum=sum+s

sol = sum - number
print(sol)

    
