# TASK 3.
#<p>Make 'railway_fare.py' reject bad input by printing a clear error message instead of a fare when the distance is 
# zero or negative, the distance is above 3000 km, or the age is below 1 or above 120. Constraint: Use only if/elif/else; 
# do not use try/except.</p>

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
       if age >= 60:
          concession = base_fare * 40/100
       elif age < 12:
           concession = base_fare *50/100
       else:
           concession = 0

       final_fare = base_fare - concession
       print("Base fare : Rs.",base_fare) 
       print("Concession : Rs.",concession)
       print("Final fare: Rs.",final_fare)

    elif(travel_class == "3A"):
      base_fare = distance * 2.10
      concession = 0
      final_fare = base_fare - concession
      print("Base fare : Rs.",base_fare)       
      print("Concession : Rs.",concession)     
      print("Final fare: Rs.",final_fare)
  

    elif(travel_class == "2A"):
      base_fare = distance * 3.00
      concession = 0
      final_fare = base_fare - concession    
      print("Base fare : Rs.",base_fare)       
      print("Concession : Rs.",concession)      
      print("Final fare: Rs.",final_fare)

    else:
      print("Error : Invaild Travel class ! ")


