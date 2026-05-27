#importing pyhton random module
import random
secret_number=random.randint(1,10)

attempts =0
max_attempts=5



while attempts<max_attempts:
    number=int(input("enter your number"))
    attempts +=1
    if number==secret_number:
        print("correct")
        break

    elif number<secret_number:
        print("too low")

    else:
        print("too high")  

if attempts == 5:
    print("game over")
    print("the number was", secret_number)
         
        