my_list=[1,1,2,2,2,3,4,5,5,6,7,8,9,10]
my_list.append(11)
my_list=list(set(my_list))
print(my_list)

my_tuple=(1,2,3,4,5,1,2,3)
#my_tuple.append(6)
print(my_tuple)

my_set={"mahi","sachin","dhoni","virat","mahi"}
print("sachin" in my_set)
print("rohit" in my_set)
print(my_set)

a={1,2,3,4,5}
b={4,5,6,7,8}
print(a.union(b))
print(a.intersection(b))
print(a.difference(b))
print(a.symmetric_difference(b))

my_dict={"name":"mahi","age":35,"country":"Bangladesh"}
print(my_dict["name"])
print(my_dict.get("age"))
print(my_dict["country"])

courses=input("Enter courses (comma separated): ").split(",")
print(courses)

import array
grades_list=list(map(float,input("Enter grades (comma separated): ").split(",")))
grades = array.array('f', grades_list)
print(grades)