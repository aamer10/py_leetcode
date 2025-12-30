num = [2,7,11,15]
target = 9
for index1,i in enumerate(num):
    for index2,j in enumerate(num):
        if (i+j == target)&(i!=j):
                    print(index1,index2)
            
        
          