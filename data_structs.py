#create empty list
my_list = []

#append to the list
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
print(my_list)
#insert a value at the second postion
my_list.insert(1,15)

#estend the original list
my_list.extend([50,60,70])

#remove last element from the list
my_list.pop()

#sort list in asc order
my_list.sort()

#find indrex of a value within the list 
print(my_list.index(30))

print(my_list)