import board as brd
import game as gm
import evaulation as ev
import time
import math

COMP_TIME_LIMIT = 4.9
WIN = 10000 # evaluate_board'taki değerle aynı olsun diye böyle yaptım


def opponent(player):
    if player == "O":
        return "X"
    return "O"

def state_code(player):
    if player == "O": 
        return "3"
    return "1"

def get_possible_moves(board, player):
    state = state_code(player)
    possible_moves = []

    for i in range(0,7): #rows
        for j in range(1,8): #columns
            if board[i][j] == state:
                for dest in gm.get_valid_moves(board, (i,j)):
                    possible_moves.append(((i,j), dest))
    return possible_moves

def make_move(board, move, player):
    temp_board = board.copy()
    curr, dest = move

    temp_board[curr] = "0"
    temp_board[dest] = state_code(player)

    captured = []
    for i in range(0,7):
        for j in range(1,8):
            if temp_board[i][j] in ("1","3") and gm.get_valid_moves(temp_board, (i,j)) == []:
                captured.append((i,j))
    for pos in captured:
        temp_board[pos] = "0"

    return temp_board

def minimax(board, depth, alpha, beta, maximazing, ai_player, deadline ):
    if time.time() > deadline:
        raise TimeoutError

    score = ev.evaluate_board(board, ai_player)

    if score >= WIN:
        return score + depth
    if score <= -WIN:
        return score - depth
    if depth == 0:
        return score

    if maximazing:
        current = ai_player #computer's turn
    else:
        current = opponent(ai_player) # oppenent's turn

    moves = get_possible_moves(board, current)
    if moves == []:
        return score

    if maximazing:
        best = -math.inf
        for move in moves:
            value = minimax(make_move(board, move, current), depth-1, alpha, beta, False, ai_player, deadline)
            best = max(best, value)
            alpha = max(alpha, value)

            if alpha >= beta:
                break

        return best
    else:
        best = math.inf
        for move in moves:
            value = minimax(make_move(board, move,current), depth-1, alpha, beta, True, ai_player, deadline)
            best = min(best, value)
            beta = min(beta, value)

            if alpha >= beta:
                break

        return best


def choose_move(board, player):
    deadline = time.time() + COMP_TIME_LIMIT
    moves = get_possible_moves(board, player)
    if moves == []:
        return None

    best_move = moves[0] # setting a default move if the time is not enough
    completed_depth = 0
    depth = 1
    while depth <= 20:
        try:
            current_best = None
            best_value = -math.inf
            alpha = -math.inf

            for move in moves:
                value = minimax(make_move(board, move, player), depth-1, alpha, math.inf, False, player, deadline)
                if value > best_value:
                    best_value = value
                    current_best = move
                alpha = max(alpha, value)
        except TimeoutError:
            break  # If time outs and result is not done break

        best_move = current_best  #saving the result
        completed_depth = depth
        if best_value >= WIN:     # finishing when the result is clear
            break

        moves.remove(best_move)
        moves.insert(0, best_move)
        depth += 1

    print(f"Search depth: {completed_depth}")
    return best_move

