from functions import *
import os

name = input("Enter your name: ")
print(f"Welcome to MY PYTHON INTERACTIVE MENU PROGRAM, {name}!")
print("***************************************************")

ely = True

while ely == True:
    os.system('cls')
    ej = input("Do you want to start the program (y/n): ").lower()

    if ej == 'y':
        print("The program is starting...")
        print(f"Welcome to MY PYTHON INTERACTIVE MENU PROGRAM, {name}!")
        print("***************************************************")

        print("\n\n\t\t**********************************\n\t\tChoose:\n\t\t1.) Printing in Python\n\t\t2.) Variables in Python\n\t\t3.) Conditional Statements\n\t\t4.) Looping Statements\n\t\t5.) Functions\n\t\t6.) Arrays\n\t\t7.) Dictionary\n\t\t8.) Exit\n\t\t**********************************  ")
        
        choice = input("\n\nWhat program should we run? ")

        while True:  
            if choice == '1':
                print("\nPRINTING IN PYTHON")
                print("++++++++++++++++++++++++++++++++++")
                print("\n\tDEFINITION:")
                print("\tPrinting in Python - means displaying messages or results so you can understand the output \n\tof your program.")
                print("\n\tEXAMPLE:")
                print("\n\tprint(\"Hello, World!\") ")
                print("\n\n\tOUTPUT:")
                print("\n\tHello, World!")
                print("\nA -  Activity 1\nB - Activity 2\nC - Activity 3\nD - code_challenge 1\nM - Menu")
        
                choose = input("\n\nWhat program to run? ").lower()
        
                if choose == 'a':
                    print(f"\nYou've selected number {choose}")
                    print("\n\nWelcome to my activity about printing in Python.")
                    print("__________________________________________")
                    Activity1()
                    print("__________________________________________\n\n")
                    continue
                elif choose == 'b':
                    print(f"\nYou've selected number {choose}")
                    print("\n\nWelcome to my activity about printing in Python.")
                    print("__________________________________________")
                    Activity2()
                    print("__________________________________________\n\n")
                    continue
                elif choose == 'c':
                    print(f"\nYou've selected number {choose}")
                    print("\n\nWelcome to my activity about printing in Python.")
                    print("__________________________________________")
                    Activity3()
                    print("__________________________________________\n\n")
                    continue
                elif choose == 'd':
                    print(f"\nYou've selected number {choose}")
                    print("\n\nWelcome to my code challenge about printing in Python.")
                    print("__________________________________________")
                    code_challenge1()
                    print("__________________________________________\n\n")
                    continue
                elif choose == 'm':
                    print("Proceeding to Menu...")
                    break
                else:
                    print("Invalid input, try again")
                    continue

            elif choice == '2':
                print("\nVARIABLES & PRINTING IN PYTHON")
                print("++++++++++++++++++++++++++++++++++")
                print("\n\tDEFINITION:")
                print("\tVariables in Python - is a name that refers to a value stored in the computer’s memory.\n\tIt works like a container that holds data, which you can access or change later in your program.")
                print("\n\tEXAMPLE:")
                print("\n\tname = \"marianne\"\n\tprint(\"My name is\", name) ")
                print("\n\n\tOUTPUT:")
                print("\n\tMy name is marianne")
                print("\nA -  Activity 4\nB - Activity 5\nC - Activity 6\nD - Activity 7\nE - Activity 8\nF - Activity 9\nG - code_challenge 2\nM - Menu")
        
                mari = input("\n\nWhat program to run? ").lower()

                if mari == 'a':
                    print(f"\nYou've selected number {mari}")
                    print("\n\nWelcome to my activity about variables & printing in Python.")
                    print("__________________________________________")
                    Activity4()
                    print("__________________________________________\n\n")
                    continue
                elif mari == 'b':
                    print(f"\nYou've selected number {mari}")
                    print("\n\nWelcome to my activity about variables printing in Python.")
                    print("__________________________________________")
                    Activity5()
                    print("__________________________________________\n\n")
                    continue
                elif mari == 'c':
                    print(f"\nYou've selected number {mari}")
                    print("\n\nWelcome to my activity about variables printing in Python.")
                    print("__________________________________________")
                    Activity6()
                    print("__________________________________________\n\n")
                    continue
                elif mari == 'd':
                    print(f"\nYou've selected number {mari}")
                    print("\n\nWelcome to my activity about variables printing in Python.")
                    print("__________________________________________")
                    Activity7()
                    print("__________________________________________\n\n")
                    continue
                elif mari == 'e':
                    print(f"\nYou've selected number {mari}")
                    print("\n\nWelcome to my activity about variables printing in Python.")
                    print("__________________________________________")
                    Activity8()
                    print("__________________________________________\n\n")
                    continue
                elif mari == 'f':
                    print(f"\nYou've selected number {mari}")
                    print("\n\nWelcome to my activity about variables printing in Python.")
                    print("__________________________________________")
                    Activity9()
                    print("__________________________________________\n\n")
                    continue
                elif mari == 'g':
                    print(f"\nYou've selected number {mari}")
                    print("\n\nWelcome to my code challenge about variables printing in Python.")
                    print("__________________________________________")
                    code_challenge2()
                    print("__________________________________________\n\n")
                    continue
                elif mari == 'm':
                    print("Proceeding to Menu...")
                    break
                else:
                    print("Invalid input, try again")
                    continue

            elif choice == '3':
                print("\nCONDITIONAL STATEMENT IN PYTHON")
                print("++++++++++++++++++++++++++++++++++")
                print("\n\tDEFINITION:")
                print("\tConditional Statement - allow a program to make decisions by running specific\n\tblocks of code only when certain conditions are true. They use structures such as\n\tif, elif, and else to determine which actions the program should take based on the given conditions.")
                print("\n\tEXAMPLE:")
                print("\n\tnumber = 5\n\n\tif number > 0:\n\t\tprint(\"Positive\")\n\telse:\n\t\tprint(\"Not positive\")")
                print("\n\n\tOUTPUT:")
                print("\n\tPositive")
                print("\nA - Activity 10\nB - Activity 11\nC - code_challenge 3\nD - code_challenge 4\nE - code_challenge 5\nM - Menu")
        
                luke = input("\n\nWhat program to run? ").lower()
                
                if luke == 'a':
                    print(f"\nYou've selected number {luke}")
                    print("\n\nWelcome to my activity about conditional statement in Python.")
                    print("__________________________________________")
                    Activity10()
                    print("__________________________________________\n\n")
                    continue
                elif luke == 'b':
                    print(f"\nYou've selected number {luke}")
                    print("\n\nWelcome to my activity about conditional statement in Python.")
                    print("__________________________________________")
                    Activity11()
                    print("__________________________________________\n\n")
                    continue
                elif luke == 'c':
                    print(f"\nYou've selected number {luke}")
                    print("\n\nWelcome to my code challenge about conditional statement in Python.")
                    print("__________________________________________")
                    code_challenge3()
                    print("__________________________________________\n\n")
                    continue
                elif luke == 'd':
                    print(f"\nYou've selected number {luke}")
                    print("\n\nWelcome to my code challenge about conditional statement in Python.")
                    print("__________________________________________")
                    code_challenge4()
                    print("__________________________________________\n\n")
                    continue
                elif luke == 'e':
                    print(f"\nYou've selected number {luke}")
                    print("\n\nWelcome to my code challenge about conditional statement in Python.")
                    print("__________________________________________")
                    code_challenge5()
                    print("__________________________________________\n\n")
                    continue
                elif luke == 'm':
                    print("Proceeding to Menu...")
                    break
                else:
                    print("Invalid input, try again")
                    continue

            elif choice == '4':
                print("\nLOOPING STATEMENT IN PYTHON")
                print("++++++++++++++++++++++++++++++++++")
                print("\n\tDEFINITION:")
                print("\tLooping Statement - allow a program to run the same block of code repeatedly.")
                print("\n\tEXAMPLE:")
                print("\n\tfor i in range(3):\n\t\t print(\"Hello\")")
                print("\n\n\tOUTPUT:")
                print("\n\tHello\n\tHello\n\tHello")
                print("\nA - Activity 12\nB - Activity 13\nC - Activity 14\nD - Activity 15\nE - Activity 16\nF - Activity 17\nG - Activity 18\nH - Activity 19\nI - Activity 20\nJ - Activity 21\nK - Activity 22\nL - code_challenge 6\nM - code_challenge 7\nN - code_challenge 8\nO - code_challenge 9\nP - code_challenge 10\nQ - code_challenge 11\nR - code_challenge 12\nS - code_challenge 13\nT - code_challenge 14\nU - Menu")

                el = input("\n\nWhat program to run? ").lower()

                if el == 'a':
                    print(f"\nYou've selected number {el}")
                    print("\n\nWelcome to my activity about looping statement in Python.")
                    print("__________________________________________")
                    Activity12()
                    print("__________________________________________\n\n")
                elif el == 'b':
                    print(f"\nYou've selected number {el}")
                    print("\n\nWelcome to my activity about looping statement in Python.")
                    print("__________________________________________")
                    Activity13()
                    print("__________________________________________\n\n")
                elif el == 'c':
                    print(f"\nYou've selected number {el}")
                    print("\n\nWelcome to my activity about looping statement in Python.")
                    print("__________________________________________")
                    Activity14()
                    print("__________________________________________\n\n")
                elif el == 'd':
                    print(f"\nYou've selected number {el}")
                    print("\n\nWelcome to my activity about looping statement in Python.")
                    print("__________________________________________")
                    Activity15()
                    print("__________________________________________\n\n")
                    continue
                elif el == 'e':
                    print(f"\nYou've selected number {el}")
                    print("\n\nWelcome to my activity about looping statement in Python.")
                    print("__________________________________________")
                    Activity16()
                    print("__________________________________________\n\n")
                elif el == 'f':
                    print(f"\nYou've selected number {el}")
                    print("\n\nWelcome to my activity about looping statement in Python.")
                    print("__________________________________________")
                    Activity17()
                    print("__________________________________________\n\n")
                elif el == 'g':
                    print(f"\nYou've selected number {el}")
                    print("\n\nWelcome to my activity about looping statement in Python.")
                    print("__________________________________________")
                    Activity18()
                    print("__________________________________________\n\n")
                elif el == 'h':
                    print(f"\nYou've selected number {el}")
                    print("\n\nWelcome to my activity about looping statement in Python.")
                    print("__________________________________________")
                    Activity19()
                    print("__________________________________________\n\n")
                elif el == 'i':
                    print(f"\nYou've selected number {el}")
                    print("\n\nWelcome to my activity about looping statement in Python.")
                    print("__________________________________________")
                    Activity20()
                    print("__________________________________________\n\n")
                elif el == 'j':
                    print(f"\nYou've selected number {el}")
                    print("\n\nWelcome to my activity about looping statement in Python.")
                    print("__________________________________________")
                    Activity21()
                    print("__________________________________________\n\n")
                elif el == 'k':
                    print(f"\nYou've selected number {el}")
                    print("\n\nWelcome to my activity about looping statement in Python.")
                    print("__________________________________________")
                    Activity22()
                    print("__________________________________________\n\n")
                elif el == 'l':
                    print(f"\nYou've selected number {el}")
                    print("\n\nWelcome to my code challenge about looping statement in Python.")
                    print("__________________________________________")
                    code_challenge6()
                    print("__________________________________________\n\n")
                elif el == 'm':
                    print(f"\nYou've selected number {el}")
                    print("\n\nWelcome to my code challenge about looping statement in Python.")
                    print("__________________________________________")
                    code_challenge7()
                    print("__________________________________________\n\n")
                elif el == 'n':
                    print(f"\nYou've selected number {el}")
                    print("\n\nWelcome to my code challenge about looping statement in Python.")
                    print("__________________________________________")
                    code_challenge8()
                    print("__________________________________________\n\n")
                elif el == 'o':
                    print(f"\nYou've selected number {el}")
                    print("\n\nWelcome to my code challenge about looping statement in Python.")
                    print("__________________________________________")
                    code_challenge9()
                    print("__________________________________________\n\n")
                elif el == 'p':
                    print(f"\nYou've selected number {el}")
                    print("\n\nWelcome to my code challenge about looping statement in Python.")
                    print("__________________________________________")
                    code_challenge10()
                    print("__________________________________________\n\n")
                elif el == 'q':
                    print(f"\nYou've selected number {el}")
                    print("\n\nWelcome to my code challenge about looping statement in Python.")
                    print("__________________________________________")
                    code_challenge11()
                    print("__________________________________________\n\n")
                elif el == 'r':
                    print(f"\nYou've selected number {el}")
                    print("\n\nWelcome to my code challenge about looping statement in Python.")
                    print("__________________________________________")
                    code_challenge12()
                    print("__________________________________________\n\n")
                elif el == 's':
                    print(f"\nYou've selected number {el}")
                    print("\n\nWelcome to my code challenge about looping statement in Python.")
                    print("__________________________________________")
                    code_challenge13()
                    print("__________________________________________\n\n")
                elif el == 't':
                    print(f"\nYou've selected number {el}")
                    print("\n\nWelcome to my code challenge about looping statement in Python.")
                    print("__________________________________________")
                    code_challenge14()
                    print("__________________________________________\n\n")
                elif el == 'u':
                    print("Proceeding to Menu...")
                    break
                else:
                    print("Invalid input, try again")
                    continue

            elif choice == '5':
                print("\nFUNCTIONS IN PYTHON")
                print("++++++++++++++++++++++++++++++++++")
                print("\n\tDEFINITION:")
                print("\tFunctons in Python - is a named block of code that performs a specific task.\n\tIt is defined using the 'def' keyword and can receive input values (parameters),\n\tprocess them, and return a result.")
                print("\n\tEXAMPLE:")
                print("\n\tdef greet(name):\n\t\tprint(\"Hello, \" + name + \"!\")\n\n\tgreet(\"Paula\")")
                print("\n\n\tOUTPUT:")
                print("\n\tHello, Paula!")
                print("\nA - Activity 24\nB - Activity 25\nC - Activity 28\nM - Menu")
        
                joy = input("\n\nWhat program to run? ").lower()

                if joy == 'a':
                    print(f"\nYou've selected number {joy}")
                    print("\n\nWelcome to my activity about functions in Python.")
                    print("__________________________________________")
                    Activity24()
                    print("__________________________________________\n\n")
                    continue
                elif joy == 'b':
                    print(f"\nYou've selected number {joy}")
                    print("\n\nWelcome to my activity about functions in Python.")
                    print("__________________________________________")
                    Activity25()
                    print("__________________________________________\n\n")
                    continue
                elif joy == 'c':
                    print(f"\nYou've selected number {joy}")
                    print("\n\nWelcome to my activity about functions in Python.")
                    print("__________________________________________")
                    Activity28()
                    print("__________________________________________\n\n")
                    continue
                elif joy == 'm':
                    print("Proceeding to Menu...")
                    break
                else:
                    print("Invalid input, try again")
                    continue
                
            elif choice == '6':
                print("\nARRAYS IN PYTHON")
                print("++++++++++++++++++++++++++++++++++")
                print("\n\tDEFINITION:")
                print("\tArrays or List in Python - is a type of data structure that holds a collection of items,\n\tall of the same type, stored in a continuous section of memory.")
                print("\n\tEXAMPLE:")
                print("\n\tnumbers = [1, 2, 3]\n\tprint(numbers)")
                print("\n\n\tOUTPUT:")
                print("\n\t[1, 2, 3]")
                print("\nA - Activity 23\nB - code_challenge15\nM - Menu")

                yoj = input("\n\nWhat program to run? ").lower()

                if yoj == 'a':
                    print(f"\nYou've selected number {yoj}")
                    print("\n\nWelcome to my activity about arrays/listing in Python.")
                    print("__________________________________________")
                    Activity23()
                    print("__________________________________________\n\n")
                    continue
                elif yoj == 'b':
                    print(f"\nYou've selected number {yoj}")
                    print("\n\nWelcome to my code challenge about arrays/listing in Python.")
                    print("__________________________________________")
                    code_challenge15()
                    print("__________________________________________\n\n")
                    continue
                elif yoj == 'm':
                    print("Proceeding to Menu...")
                    break
                else:
                    print("Invalid input, try again")
                    continue

            elif choice == '7':
                print("\nDICTIONARY IN PYTHON")
                print("++++++++++++++++++++++++++++++++++")
                print("\n\tDEFINITION:")
                print("\tDictionary in Python - is a built-in data type in Python that stores information as pairs,\n\twhere each key is linked to a value.")
                print("\n\tEXAMPLE:")
                print("\n\tfruit = {\"apple\": \"red\"}\n\n\tprint(fruit[\"apple\"])")
                print("\n\n\tOUTPUT:")
                print("\n\tred")
                print("\nA - Activity 26\nB - Activity 27\nC - code_challenge 16\nM - Menu")

                elyan = input("\n\nWhat program to run? ").lower()

                if elyan == 'a':
                    print(f"\nYou've selected number {elyan}")
                    print("\n\nWelcome to my activity about dictionary in Python.")
                    print("__________________________________________")
                    Activity26()
                    print("__________________________________________\n\n")
                    continue
                elif elyan == 'b':
                    print(f"\nYou've selected number {elyan}")
                    print("\n\nWelcome to my activity about dictionary in Python.")
                    print("__________________________________________")
                    Activity27()
                    print("__________________________________________\n\n")
                    continue
                elif elyan == 'b':
                    print(f"\nYou've selected number {elyan}")
                    print("\n\nWelcome to my activity about dictionary in Python.")
                    print("__________________________________________")
                    code_challenge16()
                    print("__________________________________________\n\n")
                    continue
                elif elyan == 'm':
                    print("Proceeding to Menu...")
                    break
                else:
                    print("Invalid input, try again")
                    continue

            elif choice == '8':
                print("Exiting the program...")
                break    
    elif ej == 'n':
        print("The program is closing...")
        print("Thank you<3... ")
        break
    
    else:
        print("Try again...")
        continue

