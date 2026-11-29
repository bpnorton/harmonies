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


def score_basic_tokens(game_board: GameBoard):
    """
    Score all of the individual hexes on the board based on the ruleset.
    """
    score = 0
    for target_hex in game_board.hexes:
        tokens = [token.type.value for token in target_hex.tokens]

        # basic token scores for 1 target_hex configurations
        if tokens in ([4], [2]):
            score += 1
        if tokens in ([3, 4], [2, 2]):
            score += 3
        if tokens in ([3, 3, 4], [2, 2, 2]):
            score += 7
    return score

def score_grass(game_board: GameBoard):
    """
    Score all of the 'grass' configurations on the board.
    """
    score = 0
    scored_grass_coordinates = []
    for target_hex in game_board.hexes:
        tokens = [token.type.value for token in target_hex.tokens]
        if tokens == [1] and target_hex.coordinates not in scored_grass_coordinates:
            grass_tokens = [target_hex]
            scored_grass_coordinates.append(target_hex.coordinates)

            while grass_tokens:
                grass_token = grass_tokens.pop()

                for neighbor in grass_token.neighbors:
                    if ([token.type.value for token in neighbor.tokens] == [1]
                        and neighbor.coordinates not in scored_grass_coordinates):
                        grass_tokens.append(neighbor)
                        scored_grass_coordinates.append(neighbor.coordinates)
            score += 5
    return score

def score_houses(game_board: GameBoard):
    """
    Score all of the 'houses' constructed on the board.
    """
    score = 0
    for target_hex in game_board.hexes:
        tokens = [token.type.value for token in target_hex.tokens]

        # score for 'houses'
        if tokens in ([2, 5], [5, 5], [3, 5]):
            neighbor_types = []
            for neighbor in target_hex.neighbors:
                if neighbor.tokens.type.value not in neighbor_types:
                    neighbor_types.append(neighbor.tokens.type.value)
            if len(neighbor_types) >= 3:
                score += 5
    return score

def score_river(game_board: GameBoard):
    """
    Score the longest river on the board.
    """
    river_scores = {
        2: 2,
        3: 5,
        4: 8,
        5: 11,
        6: 15
    }
    longest_river = 0
    scored_water_coordinates = []
    for target_hex in game_board.hexes:
        tokens = [token.type.value for token in target_hex.tokens]

        if tokens == [0] and target_hex.coordinates not in scored_water_coordinates:
            water_coordinates = [target_hex.coordinates]
            water_tokens = [target_hex]
            scored_water_coordinates.append(target_hex.coordinates)

            while water_tokens:
                water_token = water_tokens.pop()

                for neighbor in water_token.neighbors:
                    neighbor_tokens = [token.type.value for token in neighbor.tokens]

                    if (neighbor_tokens == [0]
                            and neighbor.coordinates not in scored_water_coordinates):
                        water_tokens.append(neighbor)
                        water_coordinates.append(neighbor.coordinates)
                        scored_water_coordinates.append(neighbor.coordinates)

            for coords1 in water_coordinates:
                for coords2 in water_coordinates:
                    distance_apart = abs(coords1[0] - coords2[0]) + abs(coords1[1] - coords2[1])
                    longest_river = max(longest_river, distance_apart)

    if longest_river >= 7:
        return 15 + ((longest_river- 6) * 4)

    return river_scores.get(longest_river, 0)

def score_incomplete_cards(player: Player):
    """
    Score all of the player's incomplete animal cards.
    """
    score = 0
    for card in player.uncompleted_cards:
        total_cubes = len(card.point_values)
        remaining_cubes = len(card.animal_cubes)
        add_score = card.point_values[total_cubes - remaining_cubes]
        score += add_score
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
