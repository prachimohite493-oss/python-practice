name = "ronit"

print(name.upper())  # sab capital letter : RONIT 
print(name.lower())  # sab samll letter : ronit 
print(len(name))     # length dekta hai : 5
print(name.title()) # pehla letter capital : Ronit 
print(name.replace("ronit", "PRACHI"))  # ronit ko prachi sei badle : PRACHI
print(name[0])  # pehla letter: r
print(name[-1])   # last letter: t
print(name[1:4])  # index 1 sei 3 tak: oni
print("o" in name) # o hai isliye: true
print(name.split()) 
print(name.count("t"))
print(name.strip().capitalize())
print(name.strip())