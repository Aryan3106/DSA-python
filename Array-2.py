from array import * 

val = array('i' , [1,2,3,4,5])

# to copy an array and multiply each element by 2
'''cpArray = array(val.typecode, (x*2 for x in val))

for i in range(0,len(val)):
    print(cpArray[i] , end = " , ")'''

# slicing an array
a = val[1:4] #slicing from index 1 to 3 [start index : end index - 1]
for i in range(len(a)):
    print(a[i] , end = " , ")

print("\n")
# to reverse an array through slicing
b = val[::-1] #slicing from end to start [start index : end index - 1 : step]
for i in range(len(b)):
    print(b[i] , end = " , ")

print("\n")

#to insert numbers in array thorugh user input
'''val2 = array('i' , [])
n = int(input("Enter a number: "))
for i in range(0,n):
    val2.append(int(input("Enter next number: ")))

print("The array is: ")
for i in range(len(val2)):
    print(val2[i] , end = " , ")''' 

print("\n")

#to search for an element in an array
arr = array('i' , [1,2,3,4,5])
x = arr.index(3) #searching for index of 3 in array
print(x)

