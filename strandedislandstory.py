survive = input("You are shipwrecked and stranded on a deserted island with no way of communication. No pieces of your ship remain undestroyed - can you survive the night: Yes or No?")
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
    if answer2 == "B" or answer2 == "b":
        print("You go back to the beach.")
        answer1 = "B" 

if answer1 == "B" or answer1 == "b":
    print("You stay on the beach.")
    answer2 = input("Back at the beach, you realize you haven't ate or drank in several days. There is a small(ish) coconut tree to your right. Do you...A: attempt to climb the tree to get a coconut or B: find something else to eat and drink?")
    if answer2 == "A" or answer2 == "a":
        print("You safely climb and get down from the coconut tree and grab a coconut with no broken bones.")
    eatcoconut = input("The coconut does not look fully ripe...or tasty either. Do you A: eat it anyway or B: don't eat it and STARVE.")
    if eatcoconut == "A" or eatcoconut == "a": 
        print("Oof. The coconut was poisonous and you died! Oh no.")
        quit()
    elif eatcoconut == "B" or eatcoconut == "b":
        print("Turns out the coconut was poisonous so it's a good thing you avoided consuming it. However, you are still very hungry and thirsty.")
        print("...")
else:
    print("That was not an option. Choose A or B and try again!")
    
    fireshelter=input("It's getting dark. You need shelter, but you need a fire, too. You won't be able to find the materials for both. Which do you prioritize: A: Fire or B: Shelter?")
    if fireshelter == "A" or fireshelter == "a":
        print("You find some wood washed up on the beach. However, it's wet and you can't start your fire! You die of hyperthermia.")
        quit()
    elif fireshelter == "B" or fireshelter == "b":
        print("You use the giant leaves from the palm tree that you just climbed to make a pretty decent mini tent. You get a good night's sleep.")
        print("...")
        answerx3 = input("In the morning, you see a large ship approaching the shore. Is it someone coming to rescue you? Do you... A: Swim out to the ship to get on the ship. B: Try to get their attention. C: Don't get on the ship! What if it's pirates?")
    if answerx3 == "A" or answerx3 == "a":
        print("You can't swim that far! You drown and die of hyperthermia.")
        quit()
    if answerx3 == "B" or answerx3 == "b":
        print("You successfully get their attention using a pocket mirror that you randomly found in ur pocket to reflect the light of the sun and are rescued! YAY!")
        quit()
    elif answerx3 == "C" or answerx3 == "c":
        print("ERM ACTUALLY, that was not pirates. You never get rescued and are stuck on that island until you of thirst and starvation. You also learned a valuable life lesson: Never judge boats by their appearances!")
        quit()
    else:
        print("That was not an option. Please only type A or B or C and try again!")