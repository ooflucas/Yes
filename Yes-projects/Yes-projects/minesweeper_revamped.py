import numpy as np
import random
mines = random.sample(range(16*16), 50)
mines = [(m // 16, m % 16) for m in mines]
flags = []
np.set_printoptions(formatter={'str_kind': lambda x: x})
board = np.full((16, 16), ' ')
mine_board = board.copy()
for i in range(len(mines)):
    mine_board[mines[i]] = '*'
def print_board(lost=False):
    if lost == False:
        for row in np.flipud(board):
            print('| ' + ' | '.join(row) + ' |')
            print('-' * 65)
        print('\n'*2)
        return
    else:
        for row in np.flipud(mine_board):
            print('| ' + ' | '.join(row) + ' |')
            print('-' * 65)
        print('\n'*2)
        return
def step(row, col):
    board[row, col] = 'X'
    res = input('step/flag/cancel')
    if res == 'step':
        if '*' in mine_board[row, col]:
            print_board(True)
            print('you lost!')
        else:
            pass
