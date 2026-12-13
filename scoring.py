"""
Scoring algorithm for adding points to the game.
"""
from player import Player
from game_board import GameBoard

# player = Player('player1', [], [])
# game_board = player.game_board


def score_game(player: Player):
    """
    Takes all of the individual ways for player to get score,
    and gives the player a total score.
    param: player: The player to have their score counted
    return: The player's total score from their board and cards
    """
    game_board = player.game_board
    total_score = 0
    total_score += score_basic_tokens(game_board)
    total_score += score_grass(game_board)
    total_score += score_houses(game_board)
    total_score += score_river(game_board)
    total_score += score_incomplete_cards(player)
    total_score += score_complete_cards(player)
    return total_score


def stack(target_hex):
    return [token.type.value for token in target_hex.tokens]


def neighbors_of(target_hex):
    return [neighbor for neighbor in target_hex.neighbors if neighbor is not None]


def distances_from(start, value):
    distances = {start: 0}
    queue = [start]
    for current in queue:
        for neighbor in neighbors_of(current):
            if stack(neighbor) == [value] and neighbor not in distances:
                distances[neighbor] = distances[current] + 1
                queue.append(neighbor)
    return distances


def score_basic_tokens(game_board: GameBoard):
    """
    Score all of the 'tree' and 'mountain' configurations on the board.
    """
    trees = {(4,): 1, (3, 4): 3, (3, 3, 4): 7}
    mountains = {(2,): 1, (2, 2): 3, (2, 2, 2): 7}
    score = 0
    for target_hex in game_board.hexes:
        tokens = tuple(stack(target_hex))
        score += trees.get(tokens, 0)
        # Mountains only score if they're next to another mountain ? this is made clear in the rulebook
        # but from the score 'card' it is not clear at all honestly
        if any(tuple(stack(n)) in mountains for n in neighbors_of(target_hex)):
            score += mountains.get(tokens, 0)
    return score


def score_grass(game_board: GameBoard):
    """
    Score all of the 'grass' configurations on the board.
    """
    score = 0
    seen = set()
    for target_hex in game_board.hexes:
        if stack(target_hex) == [1] and target_hex not in seen:
            group = distances_from(target_hex, 1)
            seen.update(group)
            if len(group) >= 2:
                score += 5
    return score


def score_houses(game_board: GameBoard):
    """
    Score all of the 'houses' constructed on the board.
    """
    score = 0
    for target_hex in game_board.hexes:
        if stack(target_hex) in ([2, 5], [3, 5], [5, 5]):
            colors = {stack(n)[-1] for n in neighbors_of(target_hex) if n.tokens}
            if len(colors) >= 3:
                score += 5
    return score


def score_river(game_board: GameBoard):
    """
    Score the longest river on the board.
    """
    river_scores = {2: 2, 3: 5, 4: 8, 5: 11, 6: 15}
    longest = 0
    for target_hex in game_board.hexes:
        if stack(target_hex) == [0]:
            longest = max(longest, max(distances_from(target_hex, 0).values()) + 1)
    if longest > 6:
        return 15 + (longest - 6) * 4
    return river_scores.get(longest, 0)


def score_incomplete_cards(player: Player):
    """
    Score all of the player's incomplete animal cards.
    """
    score = 0
    for card in player.uncompleted_cards:
        placed = len(card.point_values) - len(card.animal_cubes)
        if placed > 0:
            score += card.point_values[placed - 1]
    return score


def score_complete_cards(player: Player):
    """
    Score all of the player's complete animal cards.
    """
    score = 0
    for card in player.completed_cards:
        score += card.point_values[-1]
    return score


# score_game(player, game_board)
# def score_game(player, game_window):
#     print(game_window.game_board)


# player = Player('player1', [], [])
# game_window = GameWindow()


# score_game(player, game_window)
