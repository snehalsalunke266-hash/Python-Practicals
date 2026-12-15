def queens(board):
    r = len(board)

    if r == 8:
        return board

    for c in range(8):
        if all(c != x and abs(c-x) != r-i
               for i,x in enumerate(board)):

            result = queens(board+[c])

            if result:
                return result

board = queens([])

for c in board:
    print(". "*c + "Q " + ". "*(7-c))
