from xml.dom.minidom import ProcessingInstruction

age = 19 # This is an integer
weight = 50.16 #Float
greeting = "Hello there" #string
ismammal = True #Boolean

#Data structures - Multiple Elements in one Variable
fruits = ["Banana", "Mango", "Cherry", ] #list - ordered and changeable
cars = ("Benz", "Audi", "BMW") #Truple- Ordered and unchangeable
countries = {"America", "Jamaica", "Canada"} #set unordered and unchangeable
student = {
    "Firstname" : "Rodgers",
    "Course": "MIT",
     "Age" : 18,
    "Nationality" : "Kenyan",
    #Dictionary-key Value Pair

}

print ("student is", age , "years old")
print (weight)
print ("is animal a mammal?", ismammal)
print (fruits)
print(countries)

#Type Casting - is converting one data type to another
print(float(age))
print(int(weight))