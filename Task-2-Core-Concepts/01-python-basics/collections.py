#list
names = ['Anna', 'Bob', 'Ciara']
first_name = names[0] #accessing an item
print(first_name)

extra_name = names.insert(3, 'Dad') #adding an item
print(names)

names.remove('Dad') #removing an item
print(names)

#dictionary
student = {
    "name": "Anna",
    "age": 20,
    "course": "Computer Science"
}
#different ways of accessing items from a dictionary
name = student.get('name')
age = student['age']
print(name,'is', age ,'years old')

#tuple
names = ('Anna', 'Bob', 'Ciara')
names.add('Anna')
print(names)