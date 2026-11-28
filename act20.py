isCartoons = True
Cartoons = input("Do you watch cartoons? (yes/no): ").lower()
Cartoons = []
while isCartoons == True:

    if Cartoons == "yes":
        Cartoon_name = input("Input your favorite cartoon:")
        Cartoons.append(Cartoon_name)
        print(Cartoons)
        Cartoon1 = input("Do you want to add another cartoon? (yes/no): ").lower()

        if Cartoon1 == "yes":
            continue

        else:
            print("Graahhhhhh!")
            isCartoons = False
            break

    else:
        print("Graahhhhhh!")
        isCartoons = False
        break