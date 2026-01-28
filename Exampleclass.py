class Employee:
 #name
 #address
 #designation
 #employee_code
 def __init__(self ,name,address,designation,employee_code):
         self.name = name;
         self.address = address
         self.designation = designation
         self.employee_code = employee_code

     
 def printvalues(self):
    print(self.name,self.address,self.designation,self.employee_code)
    
class SecondEmployee(Employee):
 
 def __init__(self ,name,address,designation,employee_code,firstcompanyname,startdate,enddate,prev_designation,technologiesused,):
     super().__init__(name,address,designation,employee_code)
     self.firstcompanyname = firstcompanyname
     self.startdate = startdate
     self.enddate =  enddate
     self.prev_designation = prev_designation
     self.technologiesused = technologiesused
      
      
 def printsecondemployeevalues(self):
      print(self.firstcompanyname,self.startdate,self.enddate,self.designation,self.technologiesused)     
 
 
  
 
#x =SecondEmployee("Divili Shrikanth" ,"sanfransico usa","software Engineer","14A587")
x =SecondEmployee("Divili Shrikanth" ,"sanfransico usa","software Engineer","14A587","Osmosys software solutions","12-010-2020","31-08-2022","software Engineer","javanetpython")      
x.printvalues()
x.printsecondemployeevalues()



    
