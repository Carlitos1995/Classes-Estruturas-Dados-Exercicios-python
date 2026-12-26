def div(num1,num2):
    i=0
    while num1>=num2:
        num1=num1-num2;
        i+=1
        
    return i

n1=int(input("digite o valor de n1:"))
n2=int(input("digite o valor de n2:"))

res = div(n1,n2)
print("A resultado de",n1,"/",n2,"=",res)
