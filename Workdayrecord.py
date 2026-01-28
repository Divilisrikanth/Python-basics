class Employeerecord:
  def __init__(self,emp_id,name,country,designation,startdate,enddate,technologiesworked ,city):
      self.workdayRecord={emp_id:[name,country,designation,startdate,enddate,technologiesworked,city]}
      print(type(self.workdayRecord))
  def getvaluesforEmployeerrecord(self):
     print("inside get method:",self.workdayRecord)
     #print(type(workdayRecord))

randomemployee = Employeerecord("14a587","Divili Shrikanth" ,"usa" , "Software Engineer", "12-10-2020" , "31-08-2022" ,"java python javascript" ,"sanfransico")
randomemployee.getvaluesforEmployeerrecord()
