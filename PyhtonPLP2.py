"""
Create an empty list called my_list.
Append the following elements to my_list: 10, 20, 30, 40.
Insert the value 15 at the second position in the list.
Extend my_list with another list: [50, 60, 70].
Remove the last element from my_list.
Sort my_list in ascending order.
Find and print the index of the value 30 in my_list.
"""

my_list = []
print("my List has been created : " + str(my_list))
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
print(f"My List has been updated = {my_list} ")

#insertin 15 at second position = index 1
my_list.insert(1, 15)
print("my list has been updated again by inserting 15 " + str(my_list))
another_list = [50,60,70]

my_list.extend(another_list)
print(f" my list has been extended by another list = {another_list} \n my list is now = {my_list}")

#removing the last element by -1 index
my_list.pop()
print(f" Removed last element in my list = {my_list}")

#sorting my list
my_list.sort()

print(f"Sorted my list in ascending order = {my_list}")

for i in my_list:
    if i == 30:
        print(f"Index of value 30 in my list is = {my_list.index(i)}")
        break