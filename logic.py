iscore = 0
ihighscore = 0
ihighest_tile = 0

def calculate_board(board: list[list[int]], move: int) -> list[list[int]]: 
    '''
    Takes in Board as [][], and move, as int 0 - 3, and calculates the new board
    
    Rotates the board first to a know positon, combines, then rotates back

    Currently does not limit to digits 0-3 inclusive so can break if given invalid parameters
    '''
    global iscore, ihighscore

    nBoard, inverse = abs_rotate_board(board, move)
    cboard = merge_board(nBoard)
    fBoard, na = abs_rotate_board(cboard, inverse)

    if iscore > ihighscore:
        ihighscore = iscore

    return fBoard


def abs_rotate_board(board: list[list[int]], move: int) -> tuple[list[list[int]], int]:
    '''
    Rotates a board to a known position, so comparitively everything is combined to one side
    '''

    inverse = 4 - move
    inverse = 0 if inverse == 4 else inverse

    for i in range(move):
        board = rotate_board(board)
        
    return board, inverse

def rotate_board(board: list[list[int]]) -> list[list[int]]:
    '''
    Rotates a board 90 degrees clockwise
    '''

    rotatedBoard = [[0 for a in range(4)] for b in range(4)]

    for row in range(4):
        for col in range(4):
            rotatedBoard[col][3 - row] = board[row][col]
    
    return rotatedBoard

def merge_row(row: list[int]) -> list[int]:
    global iscore, ihighest_tile

    tiles = [num for num in row if num != 0]
    merged = []
    i = 0
    while i < len(tiles):
        if i + 1 < len(tiles) and tiles[i] == tiles[i + 1]:
            merged.append(tiles[i]*2)
            iscore += tiles[i]*2
            if tiles[i]*2 > ihighest_tile:
                ihighest_tile = tiles[i]*2
            i += 2
        else:
            merged.append(tiles[i])
            i += 1

    while len(merged) < 4:
        merged.append(0)
    
    return merged

def merge_board(board: list[list[int]]) -> list[list[int]]:
    nBoard = [merge_row(row) for row in board]
    return nBoard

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



def test():
    '''Testing to see whether the logic all works as expected.'''

    board = [
        [0, 0, 0, 2],
        [0, 2, 0, 2],
        [0, 0, 0, 0],
        [2, 2, 2, 2]
    ]

    for row in board:
        print(row)

    move = 5

    board = calculate_board(board, move)

    print("\n" + str(move))

    for row in board:
        print(row)

if __name__ == "__main__":
    test()