survive = input("You are shipwrecked and stranded on a deserted island. No pieces of your ship remain undestroyed - can you survive the night: Yes or No?")
if survive == "Yes" or survive == "yes":
    print("We'll see...")

elif survive == "No" or survive == "no":
    print("Have more faith in yourself!")

else:
    print("Answer only yes or no please and try again.")
    print(" ")
answer1 = input("There is a forest on the North of the island. Do you... A: go into the forest or B: stay on the beach?")
if answer1 == "A" or answer1 == "a":
    print("You go into the forest...")
    answer2 = input("You hear a rustling in the trees. Do you... A: Be brave and go deeper into the forest or B: go back to the beach.")
if answer2 == "A" or answer2 == "a":
    print("Boom! A giant carnvirous oranguatan leaps from the trees. You don't survive the attack.")
    quit()
else: print("Please choose A or B.")

if answer1 == "B" or answer1 == "b":
    print("You stay on the beach.")
 answer2 == input("Back at the beach, you realize you haven't ate or drank in several days. There is a small(ish) coconut tree to your right. Do you...A: attempt to climb the tree to get a coconut or B: find something else to eat and drink?")
if answer2 == "A" or answer2 == "a":
    print("You safely climb and get down from the coconut tree and grab a coconut with no broken bones.")
    

else: 
    print("That wasn't an option! Please choose A or B")