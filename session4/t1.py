# TASK 1.
#<p>Write 'railway_fare.py' that asks for the journey distance in km and the travel class (SL, 3A or 2A) and 
#prints the fare using one if-elif-else chain: SL at ₹0.80 per km, 3A at ₹2.10 per km and 2A at ₹3.00 per km.
#Print an error message for any other class. Hint: Convert the distance with `float()` before multiplying. 
#Constraint: Do not use loops.</p>

distance=(float(input("Enter a total distance of KM : ")))
travel_class=(input("Enter a class(SL, 3A or 2A) : "))

if(travel_class == "SL"):
    fare = distance * 0.80
    print("Fare : Rs." ,fare)
elif(travel_class == "3A"):
    fare=distance *2.10
    print("Fare : Rs." ,fare)
elif(travel_class == "2A"):
    fare = distance * 3.00
    print("Fare : Rs." ,fare)
else:
    print("Error : Invaild Travel class ! ")