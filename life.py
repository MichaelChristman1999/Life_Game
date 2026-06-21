def new_home(player_name):
    while True:
        answer = input('Dad: "Hello ' + player_name + '. Welcome to your new home. (Yawn/Cry)').capitalize().strip()
        if answer == "Yawn":
            answer = input('Dad: "Oh, our boy must be tired. He probably just needs some time to unwind. Let\'s put him to sleep, so he can be rested for tomorrow." (Cute yawn/Fall asleep)')
            if answer == "Cute yawn":
                print('This elicits a simultaneous "AWWW!" reaction from both of your parents. You fall asleep on your mom\'s breasts shortly after and wake up several hours later the next day.')
                print('Lifespan: 0 years, 0 months, 1 weeks')
            elif answer == "Fall asleep":
                print('Your parents are both surprised and impressed that you got yourself to fall asleep so quickly. You rest with your mom and you both wake up 12 hours later the following morning.')
            else:
                print('That choice won\'t work here. Try again!')
                continue
        elif answer == "Cry":
            print('Your mom asks Dad, "Honey, what\'s wrong with ' + player_name + '?" to which he replies "I don\'t know, maybe he\'s hungry. Let\'s find out what ' + player_name + ' wants."')
            answer = input('Mom: "Do you want any of mommy\'s milk?" (Suck on mom\'s boob milk/Keep crying)').capitalize().split()
            if answer == "Suck on mom\'s boob milk":
                answer = input('Mom: "Here you go, ' + player_name + ' , here\'s your milk."')
                if answer == "Go to sleep":
                    print('Mom replies "Well, I guess mom\'s milk was what he really needed after all". You fall asleep shortly after you drink the milk from her breasts.')
            elif answer == "Keep crying":
                answer = input('Dad: "He\'s still crying, hon. Maybe we should give him his pacifier." (Suck on pacifier/Keep crying)')
                if answer == "Suck on pacifier":
                    print('You calm down after sucking on your pacifier and your mom quickly puts you to sleep.')
                elif answer == "Keep crying":
                    answer = input('Oh, I got it. He must be tired. Let\'s put' + player_name + ' to sleep."')
            else:
                print('That choice won\'t work here. Try again!')
                continue

def hospital():
    print('For the first nine months, you\'ve never been exposed to anything other than absolute darkness and the state of oblivion.')
    print('In the ninth month, you are pushed out and then lifted closer toward a shimmering light by an unknown entity.')
    print('There is a beautiful young woman, softly holding you in her arms.')

    while True:
        player_name = str(input('Obstetrician: "It\'s a beautiful baby boy. What do you want to name him?" (Type a first name)')).capitalize()
        if len(player_name.split()) > 1:
            print('Obstetrician: "We only need a first name, mam."')
            continue
        else:
            break
    print('Mother: "' + player_name + '. I looked through a baby name book and I always thought it was a beautiful name. (yawn) Whoof, it\'s been a long day for both of us, I feel so tired."')
    while True:
        answer = input('Baby Nurse: "I\'ll help you walk outside mam since you\'re obviously feeling a bit lightheaded." (Cry and fidget around/Fall asleep)').capitalize()
        if answer == "Cry and fidget around":
            print('The nurse looks a little startled after you start crying and moving around a lot, but she quickly regains control and puts you gently back to sleep until you eventually reawaken after the long car ride.')
            new_home(player_name)
        elif answer == "Fall asleep":
            print('The nurse hands you over to your mom after she escorts you both out of the hospital. You wake up again an hour later to be greeted by your father to a new house.')
            new_home(player_name)

#def say_mom(playerName):
#    while True:
 #       answer = input('Dad: "Hi ' + playerName + '. Can you say mom?" (Mama/Gaga goo)').capitalize().strip()
  #      if answer == "Mama":
   #         answer = input('Dad: "Good job, ' + playerName + '! Can you say dad?" (Da-da/Ba-boo)').capitalize()
        #        break

            # elif answer == "Gaga goo":
            # print("Dad: No, that\'s not how you pronounce mom...Oh, never mind!")

            # else:
            # print("That choice won't work here. Try again!")
            #continue

        #if answer == "Ba-boo":
            # print("Um, well that\'s unfortunate. Maybe you'll get it next time.")

            #else:
            #print('Dad: "Oh my god! Oh my god!!! Honey, come in here. You should\'ve heard what he just said. Our baby is so smart. ' + playerName + ', I am so proud to be your father right now."')

            #answer = input("You see a car and a plane. Which would you like to take? (car/plane)")

            #if answer == "plane":
            #   print("Unfortunately you do not know how to fly...Game over!")
            #else:
                #print("You won.")


def new_game():
    while True:
        answer = input('Start a new life? (Yes/No)')
        if answer.capitalize().strip() == "No":
            print('Alright. See you next time!')
            break
        elif answer.capitalize().strip() == "Yes":
            hospital()
        else:
            print('That is not a valid choice! Please try again.')
            continue

new_game()
