

f= open("Emply.txt","w") 
f.write("Neha 450000\n")
f.write("Swati 550000\n")
f.write("Ajay 650000\n")
f.write("Rimmi 750000\n")
f.write("Meena 850000\n")
f.close()

print("file created with Employee data")
f=open("Emply.txt","r")
print(f.read())

f= open("Emply.txt","a")
f.write("Pragya 670000\n")
f.write("ayesha 57800\n")
print("updated file:")
f=open("Emply.txt")
print(f.read())

