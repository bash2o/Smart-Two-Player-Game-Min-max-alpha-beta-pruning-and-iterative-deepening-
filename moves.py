import board as brd
import game as gm
import ai_algorithm as ai
import time

def finished():
    if brd.o_list == [] and brd.x_list == []:
        return "Draw"
    if brd.o_list == []:
        return "X"
    if brd.x_list == []:
        return "O"
    return ""

def check_tinput(curr, dest, piece):
    if len(curr) != 2 or len(dest) != 2:
        return "Wrong format, please write in this format: C4 C5"
    if gm.check_pos(curr) != "0" or gm.check_pos(dest) != "0":
        return "Wrong positions please try again"
    if piece == "O":
        code = "3"
    else:
        code = "1"
    if brd.board[brd.convert_loc(curr)] != code:
        return f"There is no {piece} piece at position {curr}"
    return ""

def check_capture():
    captured_o = []
    captured_x = []

    for i in brd.o_list:
        i_indexed = brd.convert_loc(i)
        valid_moves1 = gm.get_valid_moves(brd.board, i_indexed)
        if valid_moves1 == []:
            captured_o.append(i)

    for i in brd.x_list:
        i_indexed = brd.convert_loc(i)
        valid_moves2 = gm.get_valid_moves(brd.board, i_indexed)
        if valid_moves2 == []:
            captured_x.append(i)

    for i in captured_o:
        brd.remove_piece(i, "O")
    for i in captured_x:
        brd.remove_piece(i, "X")

    return captured_o + captured_x
    


def user_move(curr, dest,piece):

    
    curr_pos = brd.convert_loc(curr)
    dest_pos = brd.convert_loc(dest)
    valid_moves = gm.get_valid_moves(brd.board, curr_pos)
    is_valid = gm.is_valid_move(dest_pos, valid_moves)

    if is_valid == False:
        return 1
    else:
        brd.set_value(curr,dest,piece)
        captured = check_capture()
        if captured != []:
            print("Captured pieces are : " + ", ".join(captured))
        return 0
    
    return 0



def comp_move(board, who_c):
    start = time.time()
    move = ai.choose_move(brd.board, who_c)
    if move is None:
        return

    curr = brd.convert_ind(move[0][0], move[0][1])
    dest = brd.convert_ind(move[1][0], move[1][1])

    brd.set_value(curr, dest, who_c)

    print(f"Computer moved: {curr} {dest} ({time.time() - start:.2f} s)")

    captured = check_capture()
    if captured != []:
        print("Captured pieces are : " + ", ".join(captured))
    
