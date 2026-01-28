def Demonstrationoftryblock():
    #this expects zero as user input
   a=int(input())

   try:
      1/a
   except Exception as e:
       print(e)
Demonstrationoftryblock()

def return_none():
    a=10
    b=20
    c=a+b
x=return_none()
print(x)
