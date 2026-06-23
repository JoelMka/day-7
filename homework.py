# str = input("Enter a string: ")
# reverses = ""
# for i in str:
#     reverses = i + reverses
# print("Reversed string:", reverses)


# sentence = ""
# while True:
#     word = input("enter the word(to finish enter stop):  ")
#     if word == "stop":
#         break
#     sentence = sentence + word + " "
# print('combined sentence:',sentence)


# a = "hello my name"
# b = a.split()
# print(b)


a = "hello i am Joel"
b = " "
c = []
for i in (a) :
    if  i != " ":
        b = b + i
    else:
        c.append(b)
        b = " "
c.append(b)
print(c)
