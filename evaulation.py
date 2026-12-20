import game as gm


def evaluate_board(board, player):
    if player == "O":
        my_code, opp_code = "3", "1"
    else:
        my_code, opp_code = "1", "3"

    my_pieces = 0
    opp_pieces = 0
    my_moves = 0
    opp_moves = 0

    for i in range(0,7):      #rows
        for j in range(1,8):  #columns
            if board[i][j] == my_code:
                my_pieces += 1
                my_moves += len(gm.get_valid_moves(board, (i,j)))
            elif board[i][j] == opp_code:
                opp_pieces += 1
                opp_moves += len(gm.get_valid_moves(board, (i,j)))

    if my_pieces == 0 and opp_pieces == 0:
        return 0          #draw
    if opp_pieces == 0:
        return 10000      # I won
    if my_pieces == 0:
        return -10000     # I lost

    piece_diff = my_pieces - opp_pieces
    move_diff = my_moves - opp_moves
    return piece_diff * 100 + move_diff
