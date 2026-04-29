"""
Tic Tac Toe Player
"""

import math
import copy

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.
    """
    x_count = sum(row.count(X) for row in board)
    o_count = sum(row.count(O) for row in board)
    
    # X siempre empieza, si hay igual cantidad le toca a X
    if x_count > o_count:
        return O
    else:
        return X


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    possible_actions = set()
    
    for i in range(3):
        for j in range(3):
            if board[i][j] == EMPTY:
                possible_actions.add((i, j))
    
    return possible_actions


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    i, j = action
    
    # Verificar que la acción sea válida
    if i < 0 or i > 2 or j < 0 or j > 2:
        raise Exception("Movimiento fuera del tablero")
    
    if board[i][j] != EMPTY:
        raise Exception("Celda ocupada")
    
    # Crear copia profunda del tablero
    new_board = copy.deepcopy(board)
    
    # Colocar la ficha del jugador actual
    new_board[i][j] = player(board)
    
    return new_board


def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    # Verificar filas
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] and board[i][0] is not None:
            return board[i][0]
    
    # Verificar columnas
    for j in range(3):
        if board[0][j] == board[1][j] == board[2][j] and board[0][j] is not None:
            return board[0][j]
    
    # Verificar diagonal principal (arriba-izquierda a abajo-derecha)
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] is not None:
        return board[0][0]
    
    # Verificar diagonal secundaria (arriba-derecha a abajo-izquierda)
    if board[0][2] == board[1][1] == board[2][0] and board[0][2] is not None:
        return board[0][2]
    
    # No hay ganador
    return None


def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    # Si hay ganador, el juego terminó
    if winner(board) is not None:
        return True
    
    # Si hay alguna celda vacía, el juego continúa
    for i in range(3):
        for j in range(3):
            if board[i][j] == EMPTY:
                return False
    
    # Tablero lleno sin ganador = empate = juego terminado
    return True


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    win = winner(board)
    
    if win == X:
        return 1
    elif win == O:
        return -1
    else:
        return 0


def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    # Si el juego terminó, no hay movimientos posibles
    if terminal(board):
        return None
    
    current_player = player(board)
    
    if current_player == X:
        # X es maximizador
        best_value = float('-inf')
        best_move = None
        
        for action in actions(board):
            value = min_value(result(board, action))
            if value > best_value:
                best_value = value
                best_move = action
        
        return best_move
    else:
        # O es minimizador
        best_value = float('inf')
        best_move = None
        
        for action in actions(board):
            value = max_value(result(board, action))
            if value < best_value:
                best_value = value
                best_move = action
        
        return best_move


def max_value(board):
    """
    Retorna el máximo valor posible desde este estado.
    X es maximizador.
    """
    if terminal(board):
        return utility(board)
    
    v = float('-inf')
    for action in actions(board):
        v = max(v, min_value(result(board, action)))
    return v


def min_value(board):
    """
    Retorna el mínimo valor posible desde este estado.
    O es minimizador.
    """
    if terminal(board):
        return utility(board)
    
    v = float('inf')
    for action in actions(board):
        v = min(v, max_value(result(board, action)))
    return v