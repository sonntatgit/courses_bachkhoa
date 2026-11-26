text = input()
months_1 = [1, 3, 5, 7, 8, 10, 12]
months_2 = [4, 6, 9, 11]

if len(text) != 10:
    print("INCORRECT")

elif (text[4] != "-") or (text[7] != "-"):
    print("INCORRECT")

else:
    year = int(text[0:4])
    month = int(text[5:7])
    day = int(text[8:10])
    


    if (month > 12):
        print("INCORRECT") 

    elif (month == 2):
        if ((year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)):
            if (day > 29):
                print("INCORRECT")
            else:
                print(str(year) + " " + str(month) + " " + str(day))
            
        else:
            if (day > 28):
                print("INCORRECT")
            else:
                print(str(year) + " " + str(month) + " " + str(day))
    
    elif (month in months_1):
        if (day > 31):
            print("INCORRECT")
        else:
            print(str(year) + " " + str(month) + " " + str(day))

    else:
        if (day > 30):
            print("INCORRECT")   
        else:     
            print(str(year) + " " + str(month) + " " + str(day))
