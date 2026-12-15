def alphabeta(tree, alpha, beta, maximum):
    if isinstance(tree, int):
        return tree

    if maximum:
        v = -float('inf')
        for child in tree:
            v = max(v, alphabeta(child,alpha,beta,False))
            alpha = max(alpha,v)
            if alpha >= beta:
                break
    else:
        v = float('inf')
        for child in tree:
            v = min(v, alphabeta(child,alpha,beta,True))
            beta = min(beta,v)
            if alpha >= beta:
                break
    return v

tree = [[3,5],[6,9],[1,2]]

print("Optimal value:",
      alphabeta(tree,-float('inf'),float('inf'),True))
