
languages_game = "  programming \n languanges"
print(len(languages_game))
print(languages_game[0])
print(languages_game[0: 10])
print(languages_game)

first_name = "david"
latest_name = "ndayiringiye"
print(latest_name.strip())
full_name = f"{first_name[0].upper() + first_name[1 :]} {latest_name[0].title() + latest_name[1 :]}"
print(full_name)

car_details = 'beaute car shuold have quality vibes'
print(car_details.find("te"))
print(car_details.replace("car", "airplace"))
print("car" in car_details)
print("geme" not in car_details)

temperature = 15
if temperature <= 40 :
   print("there has cold")
elif temperature >= 20:
   print("there has semi hots")
else:
    print("there has hotest")
    
    grades = [45, 67, 83,92]
    
    for grade in grades :
        if grade >= 95:
            print(f"awarded winner grade A {grade}")
            
        elif grade <= 80:
           print(f"awarder second winer grade B {grade}")
        elif grade <= 60 :
            print(f"awarded third winner C {grade}")
        elif grade <= 50:
            print(f'you loose award keep it going up {grade}')
        else:
            print(f"you're unclassified {grade}")
    