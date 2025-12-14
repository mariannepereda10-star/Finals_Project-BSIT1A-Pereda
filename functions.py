#Activities
def Activity1():
    print("Hello World")

def Activity2():
    name = input ("What is you name .? ")
    print ("Hi" , name , "Welcome to the Matrix ")

def Activity3():
    print("Happy \n\tMonday, ")
    print("\t\tBSIT 1A \n from DLL")
    print("The Quick Brown Jumps over the Lazy Dog,")

def Activity4():
    name = input("Enter a string -> ")
    print("Your name ",len(name), "characters")

def Activity5():
    something =eval(input("Input something --> "))

    print("The data type of something is" ,type(something))

    answer = 6 + something

    print("the answer is ", answer)

def Activity6():  
    n1 = eval(input("Enter the first number :"))
    n2 = eval(input("Enter the second number :"))
    s = n1 + n2
    d = n1 - n2
    p = n1 * n2
    q = n1 / n2

    # solution = ((n1/ n2) * 100 - 5) // 300

    print("\nThe sum of", n1,"and",n2, "is" ,s)
    print("The difference of",n1,"and",n2, "is" ,d)
    print("The product of" ,n1,"and",n2, "is" ,p)
    print(n1, "exponent by" ,n2,"is" ,n1**n2)
    print("The remainder of",n1,"and",n2,"is",n1 % n2)
    print("The floor division of",n1,"and",n2,"is",n1//n2)

def Activity7():   
    a = 9
    print("the value of a is ", a)

    a += 9
    print("the value of a is ", a)

    a = a + 9
    a += 6 
    a += 12
    a *= 13
    a -= 5
    print("the value of a is ", a)

def Activity8():
    balance = 2500
    withdrawal = 5000
    b = 24
    a = 12
    name1 = 'Mari'
    name2 = 'Ely'
    print(b >= a )
    print(name1 != name2)

def Activity9():
    username = 'mari'
    password = 'elyan12'

    print(username == 'mari' )
    print((username == 'mari' ) and (password == 'elyan12' ))
    print((username == 'mari' ) or (password == 'elyan12' ))
    print (not((username == 'mari') or (password == 'elyan12')))

def Activity10():
    name = input("What is your name? ")
    print("Welcome to Jeepney bus" ,name, "!")

    loc = input("Saan bababa (DLL, Bayan): ")
    num = int(input("Ilan (1-10): "))
    money = eval(input("Magkano yung bayad? "))
    pwd = input("Are you PWD, Student, or Senior (Yes/No): ")
    total_fare = 13
    disc_rate = 0.06
    tol = num * total_fare
    if pwd.strip().lower() == "yes":
        disc = tol * 0.06
    else:
        disc = 0

    new_fare = tol - disc
    if money >= new_fare:
        change = money - new_fare
        print("\nHello" ,name, "!" "\nLocation:",loc,"\nHow many:",num,"\nPrice:",money,"\nFare:",tol," \nDiscount:",disc,"\nTotal w/wth discount:",new_fare,"\nChange:",change)
    else:
        print("\nHello" ,name, "!" "\nLocation:",loc,"\nHow many:",num,"\nPrice:",money,"\nFare:",tol," \nDiscount:",disc,"\nTotal w/wth discount:",new_fare)
        print("Sorry, the payment is insufficient.")
    
def Activity11():
    name = input ("Enter your name:")
    print("Welcome",name, "!","We will determine your temperature for today\n(cold, lukewarm, warm, hot, and above boiling hot) ")
    temp = eval(input("Please enter your temperature today -->"))
    loc = input("Enter your location: (Herta, DLL):")
    if temp >= 1 and temp <= 20:
        print("The temperature in",loc,"is cold\nPlease bring some jacket it's freezing!\nYou might also want to grab a scarf and gloves to stay warm.\nStay safe and take care",name,"!")
    elif temp >= 21 and temp <= 30:
        print("The temperature in",loc,"is lukewarm, but not too chilly.\nBringing a light layer would be a good idea. Stay safe and take care",name,"!")  
    elif temp >= 31 and temp <= 40:
        print("The temperature in",loc,"is warm and sunny.\nYou can dress lightly and enjoy the day. Don't forget your sunscreen and stay hydrated!\nStay safe and have fun",name,"!")
    elif temp >= 41 and temp <= 50:  
        print("The temperature in",loc,"is scorching hot! Stay cool and hydrated by drinking plenty of water.\nWear light, breathable clothing and don't forget your sunscreen.\nStay safe and take care",name,"!")
    elif temp >= 51 and temp <= 200:  
        print("Caution: The temperature in",loc,"is extremely hot, almost boiling point!\nTake extreme precautions to avoid heatstroke and burns.\nStay indoors if possible, and stay hydrated.Stay safe and take care",name,"!")
    else:
        print("Invalid Temperature")  

def Activity12():
    name = input("Please enter your name:")
    print("Welcome",name,"!")
    for ily in range(1, 11, 1):
        print(ily,'- Hello World')

def Activity13():
    name = input("Enter your name:")
    print("Welcome",name,"!")

    num = 0
    for mari in range(1, 11):
        number = eval(input('Enter a number:'))
        num += number 
        print(mari,'- ang aking kasagutan ayyy: ',num)
    print(num)    

def Activity14():
    name = input("Please enter your name:")
    print("Welcome to Ascending or Descending Order",name)

    wnt = input("Choose (Ascending or Descending):" )

    if wnt.lower() == "ascending":
        for x in range(1, 21):
            print(x)
    elif wnt.lower() == "descending":
        for x in range(20, 0, -1):
            print(x)
    else:
        print("Try again.")      
    
def Activity15():
    name = input("Enter your name:")
    print("Welcome to ODD Sum",name)

    odd_sum = 0
    for cote in range(1, 10):
        num = eval(input(f"{cote} - Enter a number --> "))

        if num % 2 == 1:
            odd_sum += num

    print(f"The sum of all the ODD numbers given is {odd_sum}",name)

def Activity16():
    name = input("Enter your name: ")
    print("Welcome",name,"!")

    for ely in range(1,11,1):
        print(ely,end="")

def Activity17():
    name = input("Enter your name: ")
    print("Welcome",name,"!")

    for elyan in range(1,11,1):
        for ely in range(1,elyan):
            print(ely,end=" ")
        print()

def Activity18():
    name = input("Enter your name: ")
    print("Welcome",name,"!")

    for yan in range(1,11,1):
        for mari in range(1,11,1):
            print(mari,end="")
        print(f" << e2 na nga yan -->> {yan}")

def Activity19():
    name = input("Enter your name: ")
    print("Welcome",name, "!")

    for pereds in range(1,11,1):
        for mari in range(1,pereds):
            print("*", end=' ')
        print()    

def Activity20():
    name = input("Enter your name: ")
    print("Welcome",name, "!")

    for pereds in range(1,11,1):
        for mari in range(1,pereds):
            print(">", end=' ')
        for ely in range (10,pereds,-1):
            print("*" ,end = " ")
        print()    

def Activity21():
    name = input("What is your name? ")
    print(f"Welcome to Washing Machine Logic, {name}")
    print("+++++++++++++++++++++++++++++++++++++++++++++")

    madumi = True 

    while madumi == True:
        confirm = input("Do you want to continue washing (Yes/No) ").lower()

        if confirm == 'yes':
            print("CONTINUING THE CYCLE... ")
            continue
    
        elif confirm == 'no':
            print("CYCLE STOPS")
            break
        else:
            print("Invalid choice...")
            continue

def Activity22():
    import os
    name = input("What is your name? ")
    print(f"Welcome to Guess the number, {name}")
    print("++++++++++++++++++++++++++++++++++++++++++++")

    import random

    print("Let guess the number ")

    random = random.randint(1,5)
    tries = 0
    ely = True

    while ely == True:
        num = int(input("Input a number u guess(1-5): "))
        tries += 1
        os.system('cls')
        if num == random:
            print(f"Congrats, {name}, your guess is CORRECT!!!")
            print(f"the number is {num}")
            print(f"only took {tries} tries")
            break

        else:
            print("Incorrect")
            print("Try again...")
            continue
 
def Activity23():
    fullname = 'Marianne R. Pereda'

    another = list(fullname) 
    another.reverse()
    print(another)

def Activity24():
    def greeter(name):
        print(f"Hi {name}, kamusta kana?")

    greeter("Marianne")
    greeter("Mari")
    greeter("Ely")

def Activity24_1():
    from Activity24 import greeter

    greeter("Mayang")

def Activity25():
    name  = input("What is your name: ")

    print(f"Welcome {name} to my File compiler")

    ely = True

    while ely == True:
        print("Select a program")
        print("A - Activity1\nB - Activity2\nC - Activity3\nD - Activigty 4\nE - Exit")

        cute = input("What program would you like to run: ").lower()

        if cute == "a":
            Activity1()
            continue
        elif cute == "b":
            Activity2()
            continue
        elif cute == "c":
            Activity3()
            continue
        elif cute == "d":
            Activity4()
        elif cute == "e":
            print("Exit... ")
            break
        else:
            print("try again...")



    def Activity1():
        nim = input("What is your name? ")
    def Activity2():
        ig = eval(input("How old are you? "))
    def Activity3():
        add = input("Where do you live: ")
    def Activity4():
        gen = input("Male/Female/Other: ")

def Activity26():
    film_genre = {'gen1':'romcom','gen2':'horror','gen3':'sci-fi'} 


    print(film_genre['gen3']) 

def Activity27():
    print("Adding data to dictionary")
    print(" ============================= ")
    ely = True 

    empty_dictionary = {}

    def print_anime():
        for i,j in empty_dictionary.items():
            print(f"CODE {i} TITLE -- {j}")

    while ely == True:
        keys = input("Input keys for this anime ---> ")

        value = input("Enter anime title ---> ")

        empty_dictionary[keys] = value

        choice = input("Would you like to continue adding anime (y, n, p)" ).lower()

        if choice == 'y':
            print("Continuing... ")
            continue
        elif choice == 'n':
            print("program stops ")
            break
        elif choice == 'p':
            print_anime()
            continue
        else:
            print("invalid choice")
            continue

def Activity28():
    #Step 1 
    import pygame
    import time
    import random

    # Initialize Pygame
    pygame.init()

    # Screen size
    width = 600
    height = 400
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption('Snake Game')

    # Colors (RGB)
    white = (255, 255, 255)
    black = (0, 0, 0)
    red = (213, 50, 80)
    green = (0, 255, 0)

    # Game speed and block size
    clock = pygame.time.Clock()
    speed = 10
    snake_block = 10

    # Font for messages
    font_style = pygame.font.SysFont(None, 30)


    #Step 2 
    def draw_snake(snake_list):
        for block in snake_list:
            pygame.draw.rect(screen, green, [block[0], block[1], snake_block, snake_block])

    #Step 3 
    def game_loop():
        game_over = False
        game_close = False

        # Starting position of the snake
        x = width / 2
        y = height / 2

        x_change = 0
        y_change = 0

        snake_list = []
        length_of_snake = 1

        # Generate first food
        food_x = round(random.randrange(0, width - snake_block) / 10) * 10
        food_y = round(random.randrange(0, height - snake_block) / 10) * 10

        while not game_over:

            # Loss screen
            while game_close:
                screen.fill(black)
                message = font_style.render('You Lost! Press Q-Quit or C-Play Again', True, red)
                screen.blit(message, [width / 6, height / 3])
                pygame.display.update()

                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_q:
                            game_over = True
                            game_close = False
                        elif event.key == pygame.K_c:
                            game_loop()

            # Event handling (keyboard)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    game_over = True
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_LEFT:
                        x_change = -snake_block
                        y_change = 0
                    elif event.key == pygame.K_RIGHT:
                        x_change = snake_block
                        y_change = 0
                    elif event.key == pygame.K_UP:
                        y_change = -snake_block
                        x_change = 0
                    elif event.key == pygame.K_DOWN:
                        y_change = snake_block
                        x_change = 0

            # Check if snake hits the wall
            if x >= width or x < 0 or y >= height or y < 0:
                game_close = True

            # Update position
            x += x_change
            y += y_change

            # Draw background and food
            screen.fill(black)
            pygame.draw.rect(screen, red, [food_x, food_y, snake_block, snake_block])

            # Add snake head
            snake_head = [x, y]
            snake_list.append(snake_head)

            # Remove extra segments if not growing
            if len(snake_list) > length_of_snake:
                del snake_list[0]

            # Check self-collision
            for segment in snake_list[:-1]:
                if segment == snake_head:
                    game_close = True

            # Draw the snake
            draw_snake(snake_list)

            # Update display
            pygame.display.update()

            # Check if snake eats food
            if x == food_x and y == food_y:
                food_x = round(random.randrange(0, width - snake_block) / 10) * 10
                food_y = round(random.randrange(0, height - snake_block) / 10) * 10
                length_of_snake += 1

            # Control game speed
            clock.tick(speed)

        # Quit Pygame
        pygame.quit()
        quit()

    # Start the game
    game_loop()


#Code Challenges
def code_challenge1():
    name = input("What is your name? ")
    print("\t\t\t\t\t\t*\n\t\t\t\t\t*\t\t*\n\t\t\t\t*\t\t\t\t*\n\t\t\t*\t\t\t\t\t\t*\n\t\t*\t\t\t\tHi\t\t\t\t*\n\t\t\t*\t\t\tMarianne\t\t*\n\t\t\t\t*\t\t\t\t*\n\t\t\t\t\t*\t\t*\n\t\t\t\t\t\t*")

def code_challenge2():
    cash=eval(input("Enter the cash to deposit"))
    print("Here's the cash of ")

    n1 = cash // 1000
    m1 = cash % 1000

    n2 = m1 // 500
    m2 = m1 % 500

    n3 = m2 // 200
    m3 = m2 % 200

    n4 = m3 // 100
    m4 = m3 % 100

    n5 = m4 // 50
    m5 = m4 % 50

    n6 = m5 // 20
    m6 = m5 % 20

    n7 = m6 // 10
    m7 = m6 % 10


    n8 = m7 // 5
    m8 = m7 % 5

    n9 = m8 // 1
    m9 = m8 % 1

    print("Here is your breakdown to your deposit", cash)
    print(n1 , "-P1000")
    print(n2 , "-P500")
    print(n3 , "-P200")
    print(n4 , "-P100")
    print(n5 , "-P50")
    print(n6 , "-P20")
    print(n7 , "-P10")
    print(n8 , "-P5")
    print(n9 , "-P1")

def code_challenge3():
    name = input("Enter your name: ")
    print("Welcome to Fazebuk", name)
    user_name = 'Marianne_ly'
    password = '5555'
    user = input("Please enter your username: ")
    pw = input("Please enter your password: ")

    if user == user_name and pw == password:
        print("Access Granted" , "\nWelcome",user_name,"!")
    else:
        print("Access Denied", "\nPlease try again.")

def code_challenge4():
    name = input("Enter your name: ")
    print("Welcome to ODD or EVEN", name, "!")

    num = int(input("Enter a number: "))

    if num % 2 == 0:
        print("The number is EVEN")
    else:
        print("The number is ODD")

def code_challenge5():
    name = input("Please Enter Your Name: ")
    print("Welcome to the Manga Recommender", name,"! ")
    print("Answer a few questions to find your next read.")
    genre = input("What genre do you like? (action, romance): ")
    length = input("How long should the manga be? (short, medium, long): ")
    decade = input("Which decade? (2010s, 2020s): ")

    if genre == "action":
	    if length == "short" and decade == "2010s":
	     print("Recommendation:\n 1.) All You Need is Kill (2014, 2 vols)\n 2.) Green Blood (2011-2013, Vol 5)\n 3.) Fire Punch (2016-2018, Vol 8)")
	    elif length == "short" and decade == "2020s":
	     print("Recommendation:\n 1.)Dandadan (2021, ongoing, Vol 13+)\n 2.) Kaiju No. 8 (2020, ongoing, Vol 12+)\n 3.) Choujin X (2021, ongoing, Vol 6+)")
	    elif length == "medium" and decade == "2010s":
	     print("Recommendation:\n 1.) Akame ga Kill (2010-2016, Vol 15)\n 2.) Deadman Wonderland (2007-2013, Vol 13)\n 3.) Blue Exorcist (2009, ongoing, Vol 25)")
	    elif length == "medium" and decade == "2020s":
	     print("Recommendation:\n 1.) Sakamoto Days (2020, ongoing, Vol 14+)\n 2.) Undead Unluck (2020, ongoing, Vol 18+)\n 3.) Mission: Yozakura Family (2019-2024, Vol 21)")
	    elif length == "long" and decade == "2010s":
	     print("Recommendation:\n 1.) Attack on Titan\n 2.) My Hero Academia\n 3.) Black Cover")
	    elif length == "long" and decade == "2020s":
	     print("Recommendation:\n 1.)Jujutsu Kaisen\n 2.) Undead Unluck\n 3.) Mashle: Magic and Muscles")
	    else:
	     print("Sorry, no action manga matches your selection.")

    elif genre == "romance":
	    if length == "short" and decade == "2010s":
	     print("Recommendation:\n 1.) Ao Haru Ride (Blue Spring Ride)\n 2.) Kimi ni todoke\n 3.) Taiyou no le (House of the Sun)")
	    elif length == "short" and decade == "2020s":
	     print("Recommendation:\n 1.) My Love Mix-Up! (Kieta Hatsukoi)\n 2. A Condition Called Love (Hananoi-kun to Koi no Yamai)\n 3.)How I Met My Soulmate (Watashi no Shiawase na Kekkon: The Story of Happy Marriage)")
	    elif length == "medium" and decade == "2010s":
	     print("Recommendation:\n 1.)Hirunaka no Ryuusei (Daytime Shooting Star)\n 2.) Sukitte li na yo\n 3.) Hibi Chouchou")
	    elif length == "medium" and decade == "2020s":
	     print("Recommendation:\n 1.) Horimiya (Vol 16)\n 2.) My Dress-Up Darling (Vol 6+)\n 3.) Shikimori's Not Just a Cutie")
	    elif length == "long" and decade == "2010s":
	     print("Recommendation:\n 1.) Fruits Basket (The Final)\n 2.)Nana by Ai Yazawa\n 3.) Skip Beat!")
	    elif length == "long" and decade == "2020s":
	     print("Recommendation:\n 1.) Rent-A-Girlfriend\n 2.) My Senpai is Annoying\n 3.) The 100 Girlfriends Who Really, Really, Really, Really, Really Love You")
	    else:
	     print("Sorry, no romance manga matches your selection.")

    else:
	    print("Invalid genre. Please choose from 'action', or 'romance'.")

def code_challenge6():
    number = eval(input("Please enter a number: "))
    num = 1
    for yza in range(number,0,-1):
        num *= yza
    print("the factorial of", number ,"is",num)

def code_challenge7():
    total = 0
    for kyut in range(1, 11,1): 
        number = eval(input("Enter a number: "))
        if number % 2:
            total += number
    print("The sum of all odd number is",total) 

def code_challenge8():
    print("MULTIPLICATION TABLE MAKER")
    num = int(input("Enter a number: "))
    print("Multiplication table for", num, ": ")

    for cote in range(1, 11):
        result = num * cote
        print(num ,"*", cote, "=",result)

def code_challenge9():
    print("COUNTDOWN TIMER SIMULATOR")
    num = eval(input("Enter the starting number for countdown: "))
    import time

    for ely in range (num, 0, -1):
        print(ely)
        time.sleep(1)
    
    print("Liftoff", "!")   

def code_challenge10():
    name = input("Please enter your name:")
    print("WELCOME", name, "!")

    print(" \t\t *")
    for ely in range(1,11, 1):
        for yoj in range(10, ely, -1):
            print(" ", end =' ')
        for yan in range(1, ely, 1):
            print("*", end =' ')
        for elyan in range(1, ely, 1):
            print("*", end =' ') 
        print()           

def code_challenge11():
    for m in range(1, 11, 1):
        for mari in range(10, m, -1):
            print("",end=" ")
        for p in range(1,m,-1):
            print("°", end = " ")
        for da in range(1, m, 1):
            print("°", end= " ")
        print()    

    for riri in range(10, 0, -1):               
        for x in range(10, riri, -1):
            print(" ", end="")
        for nne in range(1, riri, -1):
            print("°", end=" ")
        for reda in range(1, riri, 1):
            print("°", end=" ")
        print()

def code_challenge12():
    name = input("Enter your name: ")
    print(f"Welcome {name}!")

    for ely in range(1, 7):  
        for yan in range(7, ely, -1):
            print(" ", end="")
        for rie in range(ely, 0, -1):
            print("•" , end="")
        for yoj in range(2, ely + 1):
            print("•" , end="")
        print()

def code_challenge13():
    name = input("Enter your name -->" )
    print("Welcome",name,"!")
    for mari in range(2,6,1):
        for ely in range(0,7):
            print(" ",end=" ")
        for yza in range(6,mari,-1):
            print(" ",end=" ")
        for yan in range(3,mari):
            print("*",end=" ")
        for e in range(2,mari,1):
            print("*",end=" ")
        print()    
    for ri in range(1,3,1):
        for ly in range(0,7):
            print(" ",end=" ")
        for an in range(0 - 1,ri,1):
            print(" ",end=" ")
        for za in range(2,ri,-1):
            print("*",end=" ")
        for nne in range(3,ri,-1):
            print("*",end=" ")
        print()    
    for joy in range(2,9,1):
        for ma in range(12,joy,-1):
            print(" ",end=" ")
        for els in range(2,joy,1):
            print("*",end=" ")
        for rie in range(1,joy):
            print("*",end=" ")
        print()
    for an in range(2,10,1):
        for pe in range(12,an,-1):
            print(" ",end=" ")
        for to in range(1,an):
            print("*",end=" ")
        for re in range(2,an):
            print("*",end=" ")
        print()
    for da in range(2,13,1):
        for n in range(12,da,-1):
            print(" ",end=" ")
        for reds in range(1,da):
            print("*",end=" ")
        for tons in range(2,da):
            print("*",end=" ")
        print()
    for za in range(1,7):
        for ily in range(1,9):
            print(" ",end=" ")
        for mar in range(1,9):
            print("",end="*")
        print()

def code_challenge14():
    name = input("What is your name: ")
    print("Welcome",name, "!")
    print("++++++++++++++++++++++++++++++++++++++++++++")
    print("This is Odd number compiler, type '0' to terminate the loop")

    sum = 0
    no = "" 
    el = True

    while el == True:
        num = eval(input("\nEnter a number: "))
        if num % 2 == 1:
            print("ODD Detected")
            no += str(num) + "," 
            sum += num
            continue
        elif num == 0: 
            print("The loop stopped")
            break
        else:
            print("Even detected")
            print("Next... ")
            continue
    print(f"\nHi, {name}! The total of all odd number: {sum}")
    print(f"All odd numbers you input: {no}")
    
def code_challenge15():
    mari = []
    anne = ""

    print(" --ANIME TITLES COLLECTOR!-- ")
    print("Type 'exit' to finish collecting. \n")

    while anne != "exit":
    
        anne = input("Enter an anime name (or type 'exit' to finish collecting): ")
    
        if anne != "exit":
            mari.append(anne)
            print(f"'{anne}' has been added to your anime list.")

    print("\n--- DONE COLLECTING ---")

    print("Your Favorite Anime List:")
    for title in mari:
        print(f"- {title}")

def code_challenge16():
    import os
    import json
    os.system('cls')
    print("STUDENT INFORMATION SYSTEM")
    print("---------------------------------------")

    student_records = {}

    while True:
        print("SELECT FROM THE OPTION BELOW \nA - Add information\nB - Print a Record\nC - Search a record\nD - Modify a record\nE - Edit a record\nF - Export a record\nG - Import a record\nH - Exit  ")

        choice = input("Your choice     ---> ").lower()
    
        if choice == 'a':
            os.system('cls')
            print("Adding student information")
            print("++++++++++++++++++++++")
            student_id = input("Key search for this student use this pattern(course - IDNO) ---> ")

            first_name = input("Input student first name ---> ").upper()
            last_name = input("Input student last name ---> ").upper()
            course = input("Input student course ---> ").upper()
            email = input("Input student email address ---> ").upper()

            #adding record in the dictionary
            student_records[student_id] = [first_name,last_name,course,email]
            print("DATA SAVED")

            os.system('cls')
            continue

        elif choice == 'b':
            print("Print student record")

            for id,records in student_records.items():
                print(f"Student id {id} in student records {records}")
                continue

        elif choice == 'c':
            print("Search student record")
            print("==============================")

            search_id = input("Input id to search --->")

            for id in student_records.keys():
                if search_id in student_records.keys():
                    print("===============================")
                    print("\n\nRecord found")
                    print("===============================")
                    for i in student_records[search_id]:
                            print(f"-{i}")

                else:
                    print("===============================")
                    print("\n\nNo Record found")
                    print("===============================")

            continue

        elif choice == 'd':
            os.system('cls')
            print("Delete student record")
            print("++++++++++++++++++++++++++++++++++++++")

            search_id = input("Input id to search --->")

            for id in student_records.keys():
                if search_id in student_records.keys():
                    print("===============================")
                    print("\n\nRecord found")
                    print("===============================")
                    for i in student_records[search_id]:
                            print(f"--{i}")
                    student_records.pop(search_id)
                    print("Record deleted")     
                else:
                    print("===============================")
                    print("\n\nNo Record found")
                    print("===============================")
                break
            continue

        elif choice == 'e':
            os.system('cls')
            print("EDIT / MODIFY STUDENT RECORD")
            print(" ======================================= ")

            search_id = input("Input ID to search ----> ").lower()

            for id in student_records.keys():
                if search_id in student_records.keys():
                    print("===============================")
                    print("\n\nRecord found")
                    print("===============================")
                    for i in student_records[search_id]:
                            print(f"--{i}")

                    first_name = input("Input new student first name ---> ").upper()
                    last_name = input("Input new student last name ---> ").upper()
                    course = input("Input new student course ---> ").upper()
                    email = input("Input new student email address ---> ")

                    student_records[search_id][0] = first_name
                    student_records[search_id][1] = last_name
                    student_records[search_id][2] = course
                    student_records[search_id][3] = email

                    print("DATA UPDATED")
                    continue

                else:
                    print("===============================")
                    print("\n\nNo Record found")
                    print("===============================")
                
                
        elif choice == 'f':
            os.system('cls')
            print("Export Student Record")

            with open('student_record.json', 'w') as new_file:
                json.dump(student_records, new_file, indent=4)
        
            print("DATA EXPORTED TO JSON")

            continue

        elif choice == 'g':
            os.system('cls')
            print("Important Student Record")

            with open("student_record.json", "r") as new_file:
                student_json = json.load(new_file)

            student_records = student_json
            print("DATA IMPORTED TO JSON")

            continue

        elif choice == 'h':
            print("Exit")
            break