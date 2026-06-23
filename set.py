# set is a collection of data 

# list we declare using []
# tuple we declare using ()
# set we declare using {}

# not ordered in set
# doesnt allow duplicate values 


# set = {'luffy','zoro','sanji','nami','robin','chopper'}
# print(set)

# set = {1,2,3,4,5,6,7,8,9,10,11,10,11,12,14,9,5}  doesnot allow duplicate elements
# print(set)


# set operation

#union
#intersection
#differences


# a = {1,2,3,4,5,6}
# b = {5,6,7,8,9,10}
# print(a.union(b))
# print(a.intersection(b))
# print(a-b)


#dictionary

# key value paired datatype 
#  declared using {} 


# data = {}
# print(type(data))

# data = {'name' : 'Lufyy' , 'age' : 19 , 'desigination' : 'yonko' , 'phone' : 9895628250}
# # print(data)
# # print(data['name'])
# # print(data['desigination'])
# data = {'name': 'zoro'}
# print(data)

# data = {}
# data['name'] = 'jack'
# data['age'] = 25
# data['email'] = 'jack@gmail.com'
# print(data)
# data['name'] = 'solomon'
# print(data)


# restrictions in dictionary

# 1. keys are unique 
# 2. keya are immutable type 



# a = {'name' : 'luffy' , 'age' : 19 , 'location' : 'elbaf'}
# print(a.get("name"))
# print(a.keys())
# print(a.values())
# print(a.items())
# a.update({'name':'zoro'})
# print(a)



a = {'name' : 'luffy' , 'age' : 19 , 'location' : 'elbaf'}
for i in a:
    print(i , a[i])

for i in a.items():
    print(i)

    