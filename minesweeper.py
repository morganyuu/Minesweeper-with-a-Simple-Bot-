# Morgan Yu 261294882
# All code limited to 79 characters per line using wordWrapColumn in VS Code
# Global variables and modules
import random

# Question 1 Nested List Functions
# Part 1.1 init_board

def init_board(nb_rows, nb_cols, value):
    """
    create a 2D list (board) of size nb_rows by nb_cols filled with value.

        nb_rows: positive int
        nb_cols: positive int
        value: any immutable type
        returns: 2D list

    Examples:
    >>> init_board(3,3,0)
    [[0,0,0],[0,0,0],[0,0,0]]
    >>> init_board(4,4,'202')
    [['202','202','202','202'],['202','202','202','202'],['202','202','202','202'],['202','202','202','202']]
    """
    
    board = []
    for i in range(nb_rows):
        row = []
        
        for j in range(nb_cols):
            row.append(value) # Fill each row with the initial value
        board.append(row) # Add the completed row to the board
    
    return board 


# Part 1.2 count_total

def count_total(board, value):
    """
    Count how many times value occurs in a 2D list

        board: 2D list
        value: any type
        returns: int

    Examples:
    >>> count_total([['?', '4', '?'], ['2', '?', '?']], '?')
    4
    >>> count_total([[0, 1, 2], [3, 4, 6], [7, 8, 9]], 5)
    0
    """
    
    count = 0
    for list in board:
        
        for element in list:
            
            # Increment count if element matches the target value
            if element == value:
                count += 1 
                
    return count

# Part 1.3 is_valid_position

def is_valid_position(board, row, col):
    """
    Check if the position (row, col) is within the bounds of board

        board: 2D list
        row: int
        col: int
        returns: bool

    Examples:
    >>> board = init_board(3,3,0)
    >>> is_valid_position(board,1,1)
    True
    >>> is_valid_position(board,3,0)
    False
    """
    
    nb_rows = len(board)
    nb_cols = len(board[0])

    if row < 0 or col < 0:
        return False # Negative indices are invalid
    
    if row >= nb_rows or col >= nb_cols:
        return False # Indices beyond board size are invalid
    
    return True

# Part 1.4 get_neighbour_positions

def get_neighbour_positions(board, row, col):
    """
    Return a list of [row,col] positions adjacent to (row,col) in the board
    Includes diagonals but not (row,col) itself

        board: 2D list
        row: int
        col: int
        returns: 2D list of ints

    Examples:
    >>> board = init_board(3,3,0)
    >>> get_neighbour_positions(board,1,1)
    [[0,0],[0,1],[0,2],[1,0],[1,2],[2,0],[2,1],[2,2]]
    >>> get_neighbour_positions(board,1,2)
    [[0,1],[0,2],[1,1],[2,1],[2,2]]
    """
    
    range_of_rows = range(row-1, row+2)
    range_of_cols = range(col-1, col+2)
    neighbours = []
    
    for i in range_of_rows:
        
        for j in range_of_cols:
            
            # Skip the cell itself and check if neighbor is within bounds
            if (i,j) != (row,col) and is_valid_position(board, i, j):
                neighbours.append([i, j]) # Add valid neighbour
    
    return neighbours

# Part 1.5 count_neighbours

def count_neighbours(board, row, col, value):
    """
    Count number of neighbours of (row,col) that equal value

        board: 2D list
        row: int
        col: int
        value: any type
        returns: int

    Example:
    >>> count_neighbours([[1,1,0,0],[-1,2,1,1],[1,3,-1,2],[0,2,-1,2]],2,1,-1)
    3
    """
   
   # Get all valid neighbours
    positions = get_neighbour_positions(board, row, col) 
    count = 0
    
    for position in positions:
        r, c = position
        
        if board[r][c] == value:
            count += 1 # Increment count if neighbour matches target value
    
    return count


# Question 2 The Helper Board
# Part 2.1 new_mine_position

def new_mine_position(board):
    """
    Generate a random position (row,col) such that board[row][col] != -1.

        board: 2D list of ints
        returns: tuple of (int,int)

    Examples:
    >>> random.seed(202)
    >>> new_mine_position([[0,0,0],[0,0,0],[0,0,0]])
    (1,2)
    >>> random.seed(202)
    >>> new_mine_position([[0,1,1],[0,1,-1],[0,1,1]])
    (1,1)
    """
    
    nb_rows = len(board)
    nb_cols = len(board[0])
    
    while True:
        
        row = random.randint(0, nb_rows-1)
        col = random.randint(0, nb_cols-1)
        
        if board[row][col] != -1:
            return (row, col)

# Part 2.2 new_mine

def new_mine(board):
    """
    place a new mine on board at random position, update adjacent cell counts.

        board: 2D list of ints
        returns: None

    Examples:
    >>> random.seed(202)
    >>> board = init_board(3,3,0)
    >>> new_mine(board)
    >>> board
    [[0,1,1],[0,1,-1],[0,1,1]]
    >>> new_mine(board)
    >>> board
    [[1,2,2],[1,-1,-1],[1,2,2]]
    """
    
    r, c = new_mine_position(board) # Get valid mine position
    board[r][c] = -1
    
    for adjacent_r, adjacent_c in get_neighbour_positions(board, r, c):
        
        if board[adjacent_r][adjacent_c] != -1:
            board[adjacent_r][adjacent_c] += 1 # Increment neighbouring counts

# Part 2.3 generate_helper_board

def generate_helper_board(nb_rows, nb_cols, nb_mines):
    """
    Generate a helper board with -1 for mines and counts for neighbouring mines.

        nb_rows: positive int
        nb_cols: positive int
        nb_mines: nonnegative int
        returns: 2D list of ints

    Examples:
    >>> random.seed(202)
    >>> generate_helper_board(5,5,7)
    [[0,0,2,-1,-1],[1,1,3,-1,3],[2,-1,4,2,2],[2,-1,3,-1,2],[1,1,2,2,-1]]
    >>> generate_helper_board(7,7,0) == init_board(7,7,0)
    True
    """
    
    board = init_board(nb_rows, nb_cols, 0) # Start with empty board
    
    while 0 < nb_mines:
        new_mine(board) # Add a mine and update adjacent counts
        nb_mines-=1 # Decrement remaining mines to place
    
    return board

# Question 3 The Game Board
# Part 3.1 flag

def flag(board, row, col):
    """
    Put or remove a flag at (row,col) on game board:
        '?' -> '\u2691'
        '\u2691' -> '?'

        board: 2D list of characters
        row: int
        col: int
        returns: None
    """
    
    if board[row][col] == "?":
        board[row][col] = "\u2691" # Place flag
    
    elif board[row][col] == "\u2691":
        board[row][col] = "?" # Remove flag

# Part 3.2 reveal

def reveal(helper_board, game_board, row, col):
    """
    Reveal the cell at (row,col) using helper_board:
        Raises AssertionError if cell is mine.
        Else, shows number of neighbouring mines.

        helper_board: 2D list of ints
        game_board: 2D list of characters
        row: int
        col: int
        returns: None
    """
    
    if helper_board[row][col] == -1:
        raise AssertionError('BOOM! You lost.')
    
    else:
        # Reveal safe cell count
        game_board[row][col] = str(helper_board[row][col]) 

# Part 3.3 print_board

def print_board(board):
    """
    Print board with spaces between cells and newlines between rows.

        board: 2D list of characters
        returns: None
    """
    
    for row in board:
        print(' '.join(row))


# Question 4 Playing the Game
# Part 4.1 play

# Difficulty rates
rate_easy = 0.1
rate_medium = 0.3
rate_hard = 0.5

def play():
    """
    Initializes game loop:
        1. Get board size and difficulty
        2. Generate helper and game boards
        3. Show board, asks user to reveal or flag a cell
        4. Congratulate on win and reveal (flag) remainings mines

        No inputs
        returns: None
    """
    
    nb_rows = int(input("Enter number of rows for the board: "))
    nb_cols = int(input("Enter number of columns for the board: "))
    difficulty_level = input(
        "Choose a difficulty from [EASY, MEDIUM, HARD]: "
        ) # Due to 79 character per line
    
    if difficulty_level == "EASY":
        rate = rate_easy
    
    elif difficulty_level == "MEDIUM":
        rate = rate_medium
    
    elif difficulty_level == "HARD":
        rate = rate_hard

    nb_mines = int(nb_rows * nb_cols * rate)  # Calculate number of mines
    game_board = init_board(nb_rows, nb_cols, "?") # Initialize visible board
    # Hidden board with mines
    helper_board = generate_helper_board(nb_rows, nb_cols, nb_mines) 

    game_over = False

    while not game_over:
        # Count number of flags on board
        nb_flags = count_total(game_board, "\u2691") 
        remaining_mines = nb_mines - nb_flags # Display mines left

        print("Current Board: (" + str(remaining_mines) + " mines remaining)")
        print_board(game_board)

        action = int(input("Choose 0 to reveal or 1 to flag: "))
        action_row = int(input("Which row? "))
        action_column = int(input("Which column? "))

        if action == 1:
            flag(game_board, action_row, action_column)
        
        elif action == 0:
            reveal(helper_board, game_board, action_row, action_column)

        total_cells = nb_rows * nb_cols
        revealed_cells = 0
        
        for i in range(nb_rows):
            
            for j in range(nb_cols):
                
                if game_board[i][j] != "?" and game_board[i][j] != "\u2691":
                    revealed_cells += 1
        
        # Winning condition
        if revealed_cells == total_cells - nb_mines:
            print("Congratulations! You won!")

            for i in range(nb_rows):
                for j in range(nb_cols):
                    # Flag remaining hidden mines
                    if game_board[i][j] == "?":
                        game_board[i][j] = "\u2691" 
            
            print("Final Board:")
            print_board(game_board)
            game_over = True # End game loop

# Question 5 Making a Bot
# Part 5.1 solve_cell


def solve_cell(board, row, col, left_click, right_click):
    """
    Solve one cell for bo
        If cell is integer, left or right click neighbours taking 
        into account flagged/revealed counts.
        Else, do nothing.

        board: 2D list of characters
        row: int
        col: int
        left_click: function
        right_click: function
        returns: None
    """
    
    if board[row][col] == "?" or board[row][col] == "\u2691":
        return # Cannot solve hidden or flagged cells
    
    else:
         adjacent_mines = int(board[row][col])
         neighbours = get_neighbour_positions(board, row, col)
         flagged_neighbours = count_neighbours(board, row, col, "\u2691")
         hidden_neighbours = count_neighbours(board, row, col, "?")
         total_neighbours = len(neighbours)
         revealed_neighbours = total_neighbours - hidden_neighbours - flagged_neighbours
         # Non-mine neighbours to identify
         non_mines = total_neighbours - adjacent_mines 


    if flagged_neighbours == adjacent_mines:
        
        # Safe to reveal all remaining unknown neighbours
        for r, c in neighbours:
            
            if board[r][c] == "?":
                left_click(r, c)
    
    elif revealed_neighbours == non_mines:
        
        for i, j in neighbours:
            if board[i][j] == "?":
                right_click(i, j)

# Part 5.2 solve

def solve(board, left_click, right_click):
    """
    Solve  board using brute-force approach:
        While there is at least one '?' cell, solve_cell on all cells

        board: 2D list of characters
        left_click: function
        right_click: function
        returns: None
    """
    
    while count_total(board, "?") > 0:
        for row in range(len(board)):
            for col in range(len(board[0])):
                # Attempt to solve every cell until no '?' left
                solve_cell(board, row, col, left_click, right_click)

         

             







'''helper_board = [[2,2,3,-1,3], [-1,-1,4,-1,-1], [5,-1,4,2,2], [-1,-1,2,0,0], [2,2,1,0,0]]
game_board= [["?","?","?","\u2691","3"], ["?","?","?","\u2691","\u2691"], ["5","?","?","?","?"], ["?","?","?","?","?"], ["?","?","1","?","?"]]

def left_click(row, col):
    reveal(helper_board, game_board, row, col)

def right_click(row, col):
    flag(game_board, row, col)

solve(game_board, left_click, right_click)
print(game_board)
'''
'''solve_cell(game_board, 2, 0, left_click, right_click)
print(game_board)

solve_cell(game_board, 4, 2, left_click, right_click)
print(game_board)

'''


        



        



    



    
