x = "Davannaidu"

print(x[0])
print(x[1])
print(x[8])
print(x[9])

print(x[0:5])
print(x[5:10])
print(x[0:10:2])

# String Slicing
y = "United Kingdom"
print(y[0:])
print(y[:12])
print(y[0:len(y)])
print(y[:len(y)])

# Change the case of the string 
print(y.upper())
print(y.lower())

# First letter of each word in capital
print(y.capitalize()) 

print(y.replace("United","British"))
print(y.replace(" ","$"))   

# Split the string into list of words
My_List = " I miss my grandma and Late Grandpa"
print(My_List.split(" "))

file = "game_data.csv"
if(file.endswith(".csv")):
    print("This is a CSV file")

files = "rawgame_data.csv"
if(files.startswith("raw")):
    print("This is a raw file")

statement = "Python is a great programming language.Python is easy to learn."
print(statement.count("Python"))

demo_str = "Happy Ugadi to all"
demo_var = 27
demo_age = "27"
demo_numalpha = "27abc"
print(demo_str.isnumeric())
print(demo_age.isnumeric())
print(demo_numalpha.isalnum)
# print(demo_var.isnumeric()) isnumeric() is a string method and cannot be used with integers. It will raise an AttributeError if you try to call it on an integer variable.