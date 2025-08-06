'''
fruits = ["apple", "orange", "mango"] 
fruits[2] == fruits[-1] == fruits[100-98]
print(fruits)



history = []
first_number = int(input("first number: ")) 

names = ("joy, james, john, bob")
print (type(names))

numbers = (1)
print (type(numbers))

decimal_num = (1.0)
print (type(decimal_num))

words = (["dog", "cat", "bird", "goat", "cow"])
print (type(words))

fruit = ("mango", "banana", "apple", "orange")
print (type(fruit))


mixed = names, numbers, decimal_num, words, fruit
print (type (mixed))
'''

cultures = [
	("ngas", "ngas", "bwan", "pusdung", ("funkaya", "yala")), ("berom", "berom", "gwote", "nzem berom", ("ashui", "shou")), ("afizere", "izere", "tuwon masara", "izere day", ("angrari", "mavo"))
	    ]

print (cultures[1][4][1])

tribe = cultures[0][0]
attire = cultures[0][4][0]
food = cultures[0][2]
print ("the {} people wear {} and eats {}" .format(tribe, attire,food))

tribe, language, food, festival, cloth, greetings = cultures[2][0], cultures[2][1], cultures[2][2], cultures[2][3], cultures[2][4][0], cultures[2][4][1]

print (festival, food)

cultures[0][0] = "miyango"
print (cultures)








