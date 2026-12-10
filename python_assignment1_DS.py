'''Topic :List
1. Create a list of 5 random numbers and print the list.
2. Insert 3 new values to the list and print the updated list.
3. Try to use a for loop to print each element in the list.'''

print("*** Topic : List ***")
import random
# 1. Create a list of 5 random numbers and print the list.
l = [random.randint(1,100) for i in range(5)]
print(l)
# 2. Insert 3 new values to the list and print the updated list.
l.extend([10,12,13])
print(l)
#3. Try to use a for loop to print each element in the list.'''
for i in l :
    print(i)


'''Topic: Dictionary
1. Create a dictionary with keys 'name', 'age', and 'address' and values 'John', 25, and
'New York' respectively.
2. Add a new key-value pair to the dictionary created in Question 1 with key 'phone' and
value '1234567890'.'''

print("*** Topic : Dictionary ***")
#1. Create a dictionary with keys 'name', 'age', and 'address' and values 'John', 25, and 'New York' respectively.
d = {"name":"John","age":25, "address": "New York"}
print(d.items())
#2. Add a new key-value pair to the dictionary created in Question 1 with key 'phone' and value '1234567890'
d["phone"] = '1234567890'

#verification
print(d.items())

'''Topic: Set
1.Create a set with values 1, 2, 3, 4, and 5.
2. Add the value 6 to the set created in Question 1.
3. Remove the value 3 from the set created in Question 1.'''

print("*** Topic : Set ***")
#1.Create a set with values 1, 2, 3, 4, and 5.
s = {1,2,3,4,5}
print(s)
#2. Add the value 6 to the set created in Question 1.
s.add(6)
print(s)
#3. Remove the value 3 from the set created in Question 1.
#help(s.remove)
s.remove(3)
print(s)

'''Topic:Tuple
1. Create a tuple with values 1, 2, 3, and 4
2. Print the length of the tuple created in Question 1.'''

print("*** Topic : Tuple ***")
#1. Create a tuple with values 1, 2, 3, and 4
t = (1,2,3,4)
print(t)
#2. Print the length of the tuple created in Question 1.
print("Length of tuple is ",len(t))

