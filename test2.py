
import random, math

def showBoard(board):
    print(board[1] + '|' + board[2] + '|' + board[3])
    print('-----')
    print(board[4] + '|' + board[5] + '|' + board[6])
    print('-----')
    print(board[7] + '|' + board[8] + '|' + board[9])
    print("\n")




def WinStatus(mark):
    if board[1] == board[2] and board[1] == board[3] and board[1] == mark:
        return True
    elif (board[4] == board[5] and board[4] == board[6] and board[4] == mark):
        return True
    elif (board[7] == board[8] and board[7] == board[9] and board[7] == mark):
        return True
    elif (board[1] == board[4] and board[1] == board[7] and board[1] == mark):
        return True
    elif (board[2] == board[5] and board[2] == board[8] and board[2] == mark):
        return True
    elif (board[3] == board[6] and board[3] == board[9] and board[3] == mark):
        return True
    elif (board[1] == board[5] and board[1] == board[9] and board[1] == mark):
        return True
    elif (board[7] == board[5] and board[7] == board[3] and board[7] == mark):
        return True
    else:
        return False



def DrawStatus():
    for key in board.keys():
        if (board[key] == '*'):
            return False
    return True



def TicTacToeMinimax(board, depth, player, isMaximizing):
    if player == "X":
        otherPlayer = "O"
    else:
        otherPlayer = "X"
    if (WinStatus(player)):
        return [1 * depth, depth]
    elif (DrawStatus()):
        return [0 * depth, depth]
    elif WinStatus(otherPlayer):
        return [-1 * (9 - depth), depth]
    

    if (isMaximizing):
        bestScore = -10
        highestDepth = 1
        for key in board.keys():
            if (board[key] == '*'):
                board[key] = player
                [score, currentDepth] = TicTacToeMinimax(board, depth + 1, otherPlayer, False)
                board[key] = '*'
                # print("score: " ,score,depth)
                if (score > bestScore):
                    bestScore = score
                elif score == bestScore and currentDepth >= highestDepth:
                    highestDepth = currentDepth
                    
        return [bestScore * highestDepth, highestDepth]

    else:
        worstScore = 10
        highestDepth = 1
        for key in board.keys():
            if (board[key] == '*'):
                board[key] = player
                [score, currentDepth] = TicTacToeMinimax(board, depth + 1, otherPlayer, True)
                board[key] = '*'
                if (score < worstScore):
                    worstScore = score
                elif score == worstScore and currentDepth >= highestDepth:
                    highestDepth = currentDepth
        return [worstScore * highestDepth, highestDepth]



def turn(player):
    bestScore = -10
    bestMove = 0
    for key in board.keys():
        if (board[key] == '*'):
            board[key] = player
            score, depth = TicTacToeMinimax(board, 1, player, True)
            board[key] = '*'
            # print(bestMove, score, bestScore, "heh")
            if (score * depth > bestScore):
                bestScore = score
                bestMove = key

    board[bestMove] = player
    showBoard(board)
    gameStatus()
    return

def gameStatus():
    if WinStatus("X"):   
        print("X Wins!")
        exit()
    if WinStatus("O"):    
        print("O Wins!")
        exit()
    if DrawStatus():
        print("Draw Game")
        exit()
        


board = {1: '*', 2: '*', 3: '*',
         4: '*', 5: '*', 6: '*',
         7: '*', 8: '*', 9: '*'}



X_firstTick = random.randint(1,9)
board[5] = "X"
showBoard(board)



while any(x == "*" for x in board.values()):
    turn("O")
    turn("X")
