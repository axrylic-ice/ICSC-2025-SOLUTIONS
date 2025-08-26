import sys
import random as rd

def create_crossword(words: list) -> list:
    """
    Generate a 10x10 word search puzzle containing the given words.
    
    Args:
        words: A list of words to include in the puzzle.
        
    Returns:
        A 2D array (list of lists) representing the word search puzzle.
    """
    # WRITE YOUR CODE HERE

    # Sort longest to shortest
    words.sort(key=len, reverse=True)  
    GRID_SIZE = 10

    #HORIZONTAL VERTICAL AND DIAGONAL
    DIRECTIONS = [(0, 1), (1, 0), (1, 1)]  

    # 10 BY 10 GRID
    grid = [['' for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)] 

    #CHECK IF THE WORD CAN BE PLACED
    def can_place(word, row, col, dr, dc):
        for ch in word:
            if (not (0 <= row < GRID_SIZE and 0 <= col < GRID_SIZE)):
                return False
            if (grid[row][col] not in ('', ch)):
                return False
            row += dr
            col += dc
        return True
    
    # CHECKS IF WORDS CAN BE PLACED AND IF SO PLACE IT. IF NOT TRIES ANOTHER POSITION OR DIRECTION
    def place_word(word):
        attempts = 0
        visited = set()
        # WHILE ATTEMPTS ARE LESS THAN GRID_SIZE**2
        while (attempts < GRID_SIZE * GRID_SIZE):
            row = rd.randint(0, GRID_SIZE - 1)
            col = rd.randint(0, GRID_SIZE - 1)

            if ((row, col) in visited):
                continue
            visited.add((row, col))

            direction = DIRECTIONS[:]
            rd.shuffle(direction)

            for dir_row, dir_col in direction:
                end_row = row + dir_row * (len(word) - 1)
                end_col = col + dir_col * (len(word) - 1)
                if (0 <= end_row < GRID_SIZE and 0 <= end_col < GRID_SIZE):
                    if (can_place(word, row, col, dir_row, dir_col)):
                        for ch in word:
                            grid[row][col] = ch
                            row += dir_row
                            col += dir_col
                        return True
            attempts += 1

        print(f"{word} could not be placed.")
        return False

    for word in words:
        place_word(word.upper())

    # Fill remaining cells with random letters
    for i in range(GRID_SIZE):
        for j in range(GRID_SIZE):
            if grid[i][j] == '':
                grid[i][j] = rd.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ")

    return grid




# --- Main execution block. DO NOT MODIFY.  ---
if __name__ == "__main__":
    try:
        # Read words from first line (comma-separated)
        words_input = input().strip()
        words = [word.strip() for word in words_input.split(',')]
        
        # Generate the word search puzzle
        puzzle = create_crossword(words)
        
        # Print the result as a 2D grid
        for row in puzzle:
            print(''.join(row))
            
    except ValueError as e:
        print(f"Input Error: {e}", file=sys.stderr)
        sys.exit(1)
    except EOFError:
        print("Error: Not enough input lines provided.", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"An unexpected error occurred: {e}", file=sys.stderr)
        sys.exit(1)