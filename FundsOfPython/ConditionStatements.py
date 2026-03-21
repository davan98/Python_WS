x = 101
if(x==100):
    print("x is equal to 100")
elif(x>100):
    print("x is greater than 100")  
else:
    print("x is less than 100")

# # Nested if statement
y = 150
if(y==100):
    print("y is equal to 100")
elif(y>100):
    if((y>100) and (y<200)):
        print("y is between 100 and 200")
else:
    print("y is less than 100")

# # Loops
my_list = ["England", "India", "Australia", "South Africa"]
for country in my_list:
    print(country)
for i in range(1,5):
    print(i)

tbl_list = ["Orders", "Customers", "Products", "Suppliers"]
for i in tbl_list:
    if(i.lower() == "orders"):
        print("This is the Orders table")
    else:
        print("This is not the Orders table")

# # Nested loops Example Included
info_list = ["Orders", "Customers", "Products", "Suppliers"] 
for i in info_list:
    print(i)  
    for x in i:
        print(x)

#Break and Continue Statements
lit_list = ["Abc", "Def",  "Ghi", "Jkl"]
for i in lit_list:
    print(i)
    if(i.lower()=="def"):
        break

for i in lit_list:
    if(i.lower()=="def"):
        break
        print(i)

Frt_list = ["Abc", "Def",  "Ghi", "Jkl"]
for i in Frt_list:
    if(i.lower()=="def"):
        continue
    print(i)

 # While Loop
xyz = 1
while(xyz<5):   
    print(xyz)
    xyz = xyz + 1


abc = 1
while(1==1):
    print("Hello United Kingdom")
    abc = abc + 1
    if(abc>5):
        break