while True:
        print(" ")
        print(" ")
        print("GHANA LOTTERY CHECKER FOR GHANAIANS")

        print("   ")

        print("1. Two(2) Sure")
        print("2. Three(3) Direct")
        print("3. Five(5) Numbers")
        
        print("Select your option: ")
        
        num = int(input())
        # num = int(num)
        if num == 1:
                print("You selected the first option - Two Sure! ")
                
                number1 = int(input("Enter first number: "))
                number2 = int(input("enter second number: "))
                
                stake = int(input("enter your stake amount: "))
                
                option1answer = stake * 2
                
                print("Your stake amount for the numbers " + str(number1) + " and " + str(number2) + " is GHS " + str(option1answer))
                
                win_amount = option1answer * 240
                
                print("And your total WIN amount for the numbers "+ str(number1) + " and " + str(number2) + " will be GHS " + str(win_amount))

        elif num == 2:
                print("You selected the second option - Three Direct! ")
                
                number1 = int(input("Enter first(1) number: "))
                number2 = int(input("enter second(2) number: "))
                number3 = int(input("enter third(3) number: "))

                stake = int(input("enter your stake amount: "))

                option2answer = stake * 3
                print("Your stake amount for the numbers " + str(number1)+ " ," + str(number2) + " and " + str(number3)+ " is GHS " + str(option2answer))

                win_amount = option2answer * 240
                print("And your total WIN amount for the numbers "+ str(number1) + "," + str(number2) + " and " + str(number3) + " will be GHS " + str(win_amount))

        else:
                print("You selected the third option - Five Random Numbers! ")
                        
                number1 = int(input("Enter first(1) number: "))
                number2 = int(input("enter second(2) number: "))
                number3 = int(input("enter third(3) number: "))
                number4 = int(input("enter fourth(4) number: "))
                number5 = int(input("enter fifth(5) number: "))
        
                stake = int(input("enter your stake amount: "))

        
                option3answer = stake * 10
                print("Your stake amount for the numbers " + str(number1)+ "," + str(number2) + "," + str(number3) + "," + str(number4) + " and " + str(number5) + " is GHS " + str(option3answer))
        
                win_amount = option3answer * 240
                print("And your total WIN amount for the numbers "+ str(number1) + "," + str(number2) + ","+ str(number3) + "," + str(number4) + " and " + str(number5) + " will be GHS " + str(win_amount))

print(" ")
print(" ")