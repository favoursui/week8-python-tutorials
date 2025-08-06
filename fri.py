student = {
	   "name": "Tom",
	   "department": "computer science",
	   "grades": [{"scs 111": 90, "maths 111": 50, "physics": 70}],
	   "address": {"city": "jos", "town": "rayfield", "house no": "pl/Ray/045i5"},
	   "fav_colors": ["pink", "red", "black", "white"]
	   }
'''
print (student)

#student.pop({"fav_colour": ["pink"]})
#print (student)

student["fav_colors"].pop(0)
print (student)

student.popitem()
print (student)
'''

print (student["grades"]["scs 111"])





















