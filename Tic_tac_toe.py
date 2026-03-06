#There is *** commented code if a human is playing. There are three snippets you need to uncomment at line 113, 127, 160.


import math, random

class Letter():
    def __init__(self, alphabet):
        self.alphabet = alphabet

class miniMaxPlayer(Letter):
    def __init__(self, alphabet):
        super().__init__(alphabet)

    def findMoves(self, current_game):
        if len(current_game.available_moves()) == 9:
            index = random.randint(0,8)  # The first move is always random
        else:
            index = self.minimax(current_game, self.alphabet)['index']
        return index

    def minimax(self, gameState, player):
        '''
        miniMax function that determines the best possible move for any player, player X or player O
        '''
        maximizingPlayer = self.alphabet  #The player that maximizes, in the beginning - player X
        otherPlayer = 'O' if player == 'X' else 'X' #The other player automaticallly becomes O, if the first player is X

        
        if gameState.currentWinner == otherPlayer: #Checks if the previous move wont the game for the other player
            return {'index': None, 'utility': 1 * (gameState.num_empty_squares() + 1) if otherPlayer == maximizingPlayer else -1 * (
                        gameState.num_empty_squares() + 1)}
        elif not gameState.empty_squares():
            return {'index': None, 'utility': 0}

        if player == maximizingPlayer:
            bestMove = {'index': None, 'utility': -math.inf}  #The score becomes minimum
        else:
            bestMove = {'index': None, 'utility': math.inf}  # The score becomes minimum
        for move in gameState.available_moves(): #Goes through each move in available move and simulates the games for each move.
            gameState.tick(move, player)
            newScore = self.minimax(gameState, otherPlayer)  

            
            gameState.board[move] = '*' #After the simulation is done, the move is undone
            gameState.currentWinner = None
            newScore['index'] = move  #The next optimal move

            if player == maximizingPlayer:  # X is max player for the first step
                if newScore['utility'] > bestMove['utility']:
                    bestMove = newScore
            else:
                if newScore['utility'] < bestMove['utility']:
                    bestMove = newScore
        return bestMove


class TicTacToe():
    def __init__(self):
        self.board = self.makeBoard()
        self.currentWinner = None #When the game starts, there is no winner.

    @staticmethod
    def makeBoard():
        return ['*' for _ in range(9)]  #Creating the board with a list of integers.

    def printBoard(self):
        for row in [self.board[i*3:(i+1) * 3] for i in range(3)]:
            print(" | ".join(row)) #Printing the board by each row


    def tick(self, index, alphabet):
        if self.board[index] == '*':
            self.board[index] = alphabet
            if self.winner(index, alphabet):
                self.currentWinner = alphabet
            return True
        return False

    def winner(self, square, alphabet):

        row = math.floor(square / 3)
        row = self.board[row*3:(row+1)*3]


        if all([s == alphabet for s in row]):
            return True
        col = square % 3
        column = [self.board[col+i*3] for i in range(3)]

        if all([s == alphabet for s in column]):
            return True
        if square % 2 == 0:
            diagonal1 = [self.board[i] for i in [0, 4, 8]]

            if all([s == alphabet for s in diagonal1]):
                return True
            diagonal2 = [self.board[i] for i in [2, 4, 6]]
      
            if all([s == alphabet for s in diagonal2]):
                return True
        return False

    def empty_squares(self):
        return '*' in self.board

    def num_empty_squares(self):
        return self.board.count('*')

    def available_moves(self):
        return [i for i, k in enumerate(self.board) if k == "*"]
    
    # *** When a Human is playing.
    # def printBoardNums(self):
    #     number_board = [[str(i) for i in range(j*3,(j+1)*3)] for j in range(3)]
    #     for row in number_board:
    #         print(" | ".join(row))
    #     print()


def playGame(game, x_player, o_player):
    """
    Starts the Game
    """


    # *** When a Human is playing.
    # print("Board positions:")
    # game.printBoardNums()

    alphabet = 'X'
    while game.empty_squares():  #While there are any empty squares in the game
        if alphabet == 'O':
            square = o_player.findMoves(game) #Find the right moves for player O
        else:
            square = x_player.findMoves(game) #Find the right moves for player X
        if game.tick(square, alphabet):
            game.printBoard()
            print('')

            if game.currentWinner:
 
                print(alphabet + ' Wins!')
                exit()
            alphabet = 'O' if alphabet == 'X' else 'X'  # switches player



    print('Draw Game')


playGame(TicTacToe(), miniMaxPlayer('X'), miniMaxPlayer('O'))

"""
The game starts, as observed in various games, the output is always a draw. This is because, 
when the tic tac toe game is played optimally it will always end up in a draw.

"""
# *** When a Human is playing.
# Adding extra snippet for a human player. 
# class HumanPlayer(Letter):
#     def __init__(self, alphabet):
#         super().__init__(alphabet)

#     def findMoves(self, current_game):
#         valid = False
#         val = None
#         while not valid:
#             move = input(f"Player {self.alphabet}, enter your move (0-8): ")
#             try:
#                 val = int(move)
#                 if val not in current_game.available_moves():
#                     raise ValueError
#                 valid = True
#             except ValueError:
#                 print("Invalid square. Try again.")
#         return val
# playGame(TicTacToe(), HumanPlayer('X'), miniMaxPlayer('O')) # Make sure you comment the playGame(computers) at line 153

