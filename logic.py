iscore = 0
ihighscore = 0
ihighest_tile = 0

empty_board = [
    [0, 0, 0, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 0]
]

def calculate_board(board: list, move: int) -> list[list[int]]: 
    '''
    Takes in Board as [][], and move, as int 0 - 3, and calculates the new board
    
    '''

    # Best way will likely be to rotate to a known orientation, then can work out the same way

    newBoard = 2
    return newBoard


def abs_rotate_board(board: list, move: int) -> list[list[int]]:
    '''
    Rotates a board to a known position, so comparitively everything is combined to one side
    '''
    if move == 0:
        rotatedBoard = board
    if move == 1:
        rotatedBoard = rotate_board(board)
    if move == 2:
        rotatedBoard = rotate_board(rotate_board(board))

    inverse = 4 - move
    while move > 0:
        
    
    return rotatedBoard

def rotate_board(board: list) -> list[list[int]]:
    '''
    Rotates a board 90 degrees clockwise
    '''

    rotatedBoard = empty_board

    for row in range(4):
        for col in range(4):
            rotatedBoard[col][3 - row] = board[row][col]
    
    return rotatedBoard

def get_board() -> list[list[int]]:
    board = [
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0]
    ]
    return board

def score():
    return iscore

def highscore():
    return ihighscore

def highest_tile():
    return ihighest_tile