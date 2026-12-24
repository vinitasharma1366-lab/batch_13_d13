# for i in range(1000,3000):
#     a=i/1000
#     b=

#     if(i%2==0 and i%10==0 and i%100==0 and i%1000==0):
#         print(i)
user_input=int(input("enter a number: "))
a=(user_input//100)
b=(user_input -(a*100)) //10
c=(user_input -(a*100)-(b*10)) //1
print(c)