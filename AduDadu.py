import random
mau_main=True
while mau_main:
	
	counterplayer=0
	counterkomputer=0
	countermati=3
	 
	while True:
	 
	 komputer=random.randint(1,6)
	 
	 inputplayer=input("ketik 'roll' selain itu gw leave ")
	 
	 if inputplayer=="roll":
	 	player=random.randint(1,6)
	 	print(f"dadu lu {player}")
	 	print(f"dadu komputer {komputer}")
	 
	 else:
	 	print("serius lah bro ketik 'roll' aja napa sih? heran")
	 	break #ngambek bot nya
	 
	 if player>komputer:
	 	print("luckyman")
	 	counterplayer=counterplayer+1
	 	print(f"skor lu {counterplayer}")
	 	print(f"skor komputer {counterkomputer}")
	 	countermati=countermati-1
	 	
	 
	 if komputer>player:
	 	print("sama 70 baris kode kok kalah")
	 	counterkomputer=counterkomputer+1
	 	print(f"skor lu {counterplayer}")
	 	print(f"skor komputer {counterkomputer}")
	 	countermati=countermati-1
	 
	 if player==komputer:
	 	print("seri")
	 	print(f"skor lu {counterplayer}")
	 	print(f"skor komputer {counterkomputer}")
	 	countermati=countermati-1
	 
	 if countermati==0:
	 	print(f"skor lu sejauh ini {counterplayer}")
	 	print(f"skor komputer sejauh ini {counterkomputer}")
	 	if counterplayer>counterkomputer:
	 		print("mantap bro lu berhasil")
	 		lagi=input("main lagi? y/n")
	 		if lagi=="n":
	 			mau_main=False
	 			break
	 		else:
	 			break
	 	if counterplayer<counterkomputer:
	 		print("KURANG BERUNTUNG LU")
	 		lagi=input("main lagi? y/n")
	 		if lagi=="n":
	 			mau_main=False
	 			break
	 		else:
	 			break
	 	elif counterplayer==counterkomputer:
	 		print("seri kita bro")
	 		lagi=input("main lagi? y/n")
	 		if lagi=="n":
	 			mau_main=False
	 			break
	 		else:
	 			break
