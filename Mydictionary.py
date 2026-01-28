mydict ={"firstkey" :"apple","secondkey" :"bannana", "thirdkey" : "orange" ,2:"cherry"}
print(type(mydict))
print(mydict)

#iterating through dictionary items using for loop
for i in mydict:
    print("inside loop",i,mydict[i])
    
#accessing values or data using keys
print(mydict["firstkey"])

#updating values in dictionary
mydict["firstkey"]="Apple"
mydict["secondkey"]="Bananna"
mydict["thirdkey"]="orange"
mydict[2]="Cherry"
print(mydict)
