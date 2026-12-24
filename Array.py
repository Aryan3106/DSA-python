import array #declaration of array module
val = array.array('i' , [1,2,3,4,5]) 

for i in range(len(val)):
    print(val[i] , end = " ")

print("\n")    

for x in val: 
    print(x , end = ' , ')

print("\n")

# to reverse an array 
val.reverse()

for i in range(len(val)):
    print(val[i] , end = " ")    

print("\n")

#to insert an element in an array
val.insert(2, 10) #inserting 10 at index 2
for i in range(len(val)):
    print(val[i] , end = " , ")


# to inset an element at the end of an array
val.append(20) #inserting 20 at the end of an array
for i in range(len(val)):
    print(val[i] , end = " , ")


# to replace an element in an array
val[1] = 15 #replacing element at index 1 with 15
for i in range(len(val)):
    print(val[i] , end = " , ") 

#to copy an array
'''cpArray = array.array(val.typecode, (x for x in val))
for i in range(0,len(val)):
    print(cpArray[i] , end = " , ")'''

# to remove an element from an array
val.pop(0) #removing element at index 0
for i in range(len(val)):
    print(val[i] , end = " , ")