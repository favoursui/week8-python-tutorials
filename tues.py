'''
days_of_the_week = {"sunday", "monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "monday"}

print (days_of_the_week)
print (len(days_of_the_week))

seth = set()
print (type(seth))

names = {"joy", "james", "bob", "zainab", "peace"}
print (type(names))

figs = {1, 2, 3, 4, 5,}
print (type(figs))

float_num = {1.0, 2.0, 3.0, 4.0, 5.0}
print (type(float_num))

boolean = {True, 1}
print (len(boolean))
print (boolean)

#mixed = (names, figs, float_num, boolean)
#print (type(mixed))

pri_colours = {"red", "yellow"}

pri_colours.add("blue")
print (pri_colours)
pri_colours.add("purple")
print (pri_colours)
pri_colours.discard("green")
print(pri_colours)
pri_colours.pop()
print (pri_colours)
cleared(pri_colours) 
print (pri_colours)
'''

students_results = { "religion": "Christian",
		   "mat_num": "UJ/2018/Ed2244",
		   "course": "social studies",
		   "total score": 70,
		   "gender": "Male",
		   "department": "cocial science" }
print (type(students_results))
print (students_results)
print (students_results["mat_num"])

students_results["gender"] = "female"
students_results["religion"] = "muslim"
print (students_results)










































