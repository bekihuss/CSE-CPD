game = (input("games :"))
player = (input("wins 'a' and 'd' :"))
lst = []
for i in range (len(player)):
    lst.append(player[i])
x = lst.count('a')
y = lst.count('d')


if x > y:
	print("anton ")
elif x<y:
	print("Danik") 
elif x ==y:
	print("friendship")

