import board as brd
import game as gm
import moves as mv

users_list = []
closed_list = []

""" THIS PART IS FOR SETTING CLOSED POSITIONS """

print("\n•❅───────────────✧❅✦❅✧───────────────❅•")
print("\n")

num_closed = -1
while num_closed < 0 or num_closed > 41:
    num_closed = int(input("Enter the number of closed positions: "))


# I used this part to show suitable message to the user. It has 49-8 = 41 keys for a player to choose
degree_hset = {0: "first", 1: "second", 2: "third", 3: "fourth", 4: "fifth", 5: "sixth", 6: "seventh", 7: "eighth", 8: "ninth", 9: "tenth", 10: "eleventh", 11: "twelfth", 12: "thirteenth", 13: "fourteenth", 14: "fifteenth", 15: "sixteenth", 16: "seventeenth", 17: "eighteenth", 18: "nineteenth", 19: "twentieth", 20: "twenty-first", 21: "twenty-second", 22: "twenty-third", 23: "twenty-fourth", 24: "twenty-fifth", 25: "twenty-sixth", 26: "twenty-seventh", 27: "twenty-eighth", 28: "twenty-ninth", 29: "thirtieth", 30: "thirty-first", 31: "thirty-second", 32: "thirty-third", 33: "thirty-fourth", 34: "thirty-fifth", 35: "thirty-sixth", 36: "thirty-seventh", 37: "thirty-eighth", 38: "thirty-ninth", 39: "fortieth", 40: "forty-first", 41: "forty-second"}


i = 0
while i < num_closed:
    ans = input(f"Enter the {degree_hset[i]} closed position: ")

    if len(ans) != 2:
        print("\n***************************\nWrong typo please try again\n***************************\n")
    else:
        ans,message,code = gm.check_trules(ans,2)
        if code == "1":
            print(message)
        else:
            closed_list.append(ans)
            users_list.append(ans)
            i = i + 1
            
brd.set_values(users_list, 2) # I used number 2 is used for closed states



""" THIS PART IS FOR SETTING INITIAL O AND X POSTIONS """

print("\n•❅───────────────✧❅✦❅✧───────────────❅•")
print("\n")

i = 0
j = 0
k = 0

piece_name = ["O", "X"]
ox_list = []

state_id = 3 # O için state id'yi loop dışına aldım
while i < 8:
    #print(state_id)
    k = i
    if i >= 4:
        j = 1
        k = i-4
        state_id = 1

    ans = input(f"Enter the position of {degree_hset[k]} {piece_name[j]}: ")

    if len(ans) != 2:
        print("Wrong typo please try again")
    else:
        #print(state_id)
        ans,message,code = gm.check_trules(ans,state_id)
        if code == "1":
            print(message)
        else:
            users_list.append(ans)
            ox_list.append(ans)
            i = i + 1

brd.set_values(ox_list[:4], 3) # O ları setledik
brd.set_values(ox_list[-4:], 1) # X leri setledik



""" THIS PART IS FOR STARTER QUESTIONS"""

print("\n•❅───────────────✧❅✦❅✧───────────────❅•")
print("\n")

while True:
    who_first = input("Who is the first player?\nWrite U for user, C for computer: ")
    who_first = who_first.upper()
    if who_first == "U" or who_first == "C":
        break
    else:
        print("\n***************************\nWrong typo please try again\n***************************\n")

print("\n•❅───────────────✧❅✦❅✧───────────────❅•")
print("\n")

while True:
    who_c = input("Which pieces will be used by the computer?\nChoose between O and X: ")
    who_c = who_c.upper()
    if who_c == "O":
        who_u = "X"
        break
    elif who_c == "X":
        who_u = "O"
        break
    else:
        print("\n***************************\nWrong typo please try again\n***************************\n")



brd.show_matrix()


turn = who_first
winner = ""
while winner == "":
    if turn == "C":
        print("It's computer turn now")
        mv.comp_move(brd.board, who_c)

        brd.show_matrix()
        turn = "U"
    else:
        user_choice = input("Enter your current and target position: ").upper().split()
        
        if len(user_choice) != 2:
            print("Invalid input, please try again")
            continue
        
        user_cur, user_dest = user_choice
        is_error = mv.check_tinput(user_cur, user_dest, who_u)
        if is_error != "":
            print(is_error)
            continue
        
        if mv.user_move(user_cur, user_dest, who_u) == 1:
            print(f"You can't move to the position {user_dest}, please try again")
            continue
        
        print("Moved successfully !")
        brd.show_matrix()
        turn = "C"

    winner = mv.finished()



if winner == "Draw":
    print("\nDraw!")
elif winner == who_u:
    print("\n❅───────────────✧❅✦❅✧───────────────❅•\n")
    print("Congratulations, you won the game ^_^")
    print("\n❅───────────────✧❅✦❅✧───────────────❅•")
else:
    print("\nSorry, computer won this time. Try again later")
