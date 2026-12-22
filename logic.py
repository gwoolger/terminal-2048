score = 0
highscore = 0
highest_tile = 0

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