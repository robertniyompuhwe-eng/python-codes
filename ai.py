# temp=float(input("enter the temperature:"))
# print("is hot"if temp>=38 else "is normal")
# print("ok thanks")
# name=input("enter the name :")
# rename=name.isdigit()
# print(rename)
           
temp=float(input("enter the temperature :"))
print("c stand for celsius ,k stand for kelvin,f stands for fahrenheit")
value=input("in which value(from c to k , from k to c , from c to f , from f to c):")

if value=="from c to f":
   result=float((temp*9/5)+32)
   print(f"the tempereture in the ferhinite is:{result}°f")
elif value=="from f to c":
    result=float((temp-32)*5/9)
    print(f"the temperature from f to c is :{result}°c")
elif value=="from c to k":
    result=float(temp+273.15)
    print(f"the temperature from c to k is:{result}°k")
elif value=="from k to c":
    result=float(temp-273.15)
else :
   print("please enter the form well")

