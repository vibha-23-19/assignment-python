#Task 4.
#<p>Finish 'railway_fare.py' so it prints a neat ticket showing class, distance, age, base fare, concession 
#and final fare in ₹. Run it for (SL, 250 km, age 65), (SL, 100 km, age 8), (3A, 400 km, age 35), (2A, -50 km, age 30) 
#and (AC, 200 km, age 40), and paste all five outputs as a comment at the end of the file.</p>

distance=(float(input("Enter a total distance of KM : ")))
travel_class=(input("Enter a class(SL, 3A or 2A) : "))
age =(int(input("Enter passenger age : ")))

if distance <= 0:
    print("Error : Distance cannot be zero or negative ")
elif distance > 3000:
    print("Error : Distance cannot be above 3000 km")
elif age < 1 or age >120:
    print("Error : Age must be between 1 and 120") 
else:
    if(travel_class == "SL"):
        base_fare = distance * 0.80
        