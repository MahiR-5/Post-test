city= ["Delhi", "Mumbai", "Kolkata", "Chennai","Bangalore", "Hyderabad", "Pune", "Jaipur"]

print(city[:4])

print(city[-4:])

city.append("Bhopal")
print(city)

city.pop(0)
print(city)

city_tuple = tuple(city)
print(city_tuple)