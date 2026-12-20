"SAKIN BOARDI ya da AI ALGORITHMI IMPORT ETME, CIRCULAR IMPORT SORUNU OLUR"


pos = ""
set1 = []
set2 = []
set3 = []
set_all = []
alphabet = ["A","B","C","D","E","F","G"]

def check_trules(pos, state_id): #typo rules
    count = 0

    if is_available(pos) == "1":
        count = 2
        return [pos,count]
    
    pos = pos.upper()

    checked_pos = check_pos(pos)
    if checked_pos == "1":
        count = 1
    elif check_pos(pos) != "0":
        pos = check_pos(pos)
    
    
    if is_available(pos) == "1":
        count = 2
    else:
        if state_id == 2: # Closed yerler
            set1.append(pos)
            set_all.append(pos)
        elif state_id == 3: # O harfi olan yerler
            set2.append(pos)
            set_all.append(pos)
        elif state_id == 1: # X harfi olan yerler
            set3.append(pos)
            set_all.append(pos)

    message,code = send_error(count)
    
    return [pos,message,code]

def check_pos(pos):
    first_pos = pos[0]
    second_pos = pos[1]
    # Limit and position check
    if first_pos in alphabet and second_pos.isdigit() and int(second_pos) in range(1,8):
        return "0"
    elif second_pos in alphabet and first_pos.isdigit() and int(first_pos) in range(1,8):
        return reverse_indexes(first_pos, second_pos)
    else:
        return "1"

def reverse_indexes(first_pos,second_pos):
    temp_pos = second_pos
    second_pos = first_pos
    first_pos = temp_pos
    pos = first_pos + second_pos
    return pos

def send_error(count):
    if count == 1:
        message = "\n********************************\nWrong positions please try again\n********************************\n"
        code = "1"
        return [message,code]
    elif count == 2:
        message = "\n*****************************************\nYou can not write the same position again\n*****************************************\n"
        code = "1"
        return [message,code]
    return ["","0"]
    
def is_available(pos):
    if pos in set_all:
        return "1"
    elif pos == "":
        return "0"
    else:
        return "0"

def get_valid_moves(board, curr): 
    valid_moves = []
    curr_y, curr_x = curr           # A1-> 6,1 -> y,x
    up = ((curr_y - 1), curr_x)     # A2 -> 5,1 -> y,x
    down = ((curr_y + 1), curr_x)   # A0 -> 7,1 -> y,x
    left = (curr_y, (curr_x - 1))   # *0 -> 6,0 -> y,x
    right = (curr_y, (curr_x + 1))  # B1 -> 6,2 -> y,x

    if curr_y > 0 and board[up] == "0":
        valid_moves.append(up)
    if curr_y < 6 and board[down] == "0":
        valid_moves.append(down)
    if curr_x != 1 and board[left] == "0":
        valid_moves.append(left)
    if curr_x < 7 and board[right] == "0":
        valid_moves.append(right)

    return valid_moves

def is_valid_move(dest, valid_moves):
    if dest in valid_moves:
        return True
    return False
