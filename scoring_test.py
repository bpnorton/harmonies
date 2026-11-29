"""
Scoring algorithm for adding points to the game.
"""
from player import Player
from game_board import GameBoard
from gui import GameWindow

# should players have a game_board rather than a game_window,
# and each function in game_state is passed the player that it wants as well as
# the game board? i have to check what is in game state more

# player = Player('player1', [], [])
# game_board = player.game_board


def score_game(player: Player, game_board: GameBoard):
    total_score = 0
    total_score += score_basic_tokens(game_board)
    total_score += score_grass(game_board)
    total_score += score_houses(game_board)
    total_score += score_river(game_board)
    total_score += score_incomplete_cards(player)
    total_score += score_complete_cards(player)
    return total_score


def score_basic_tokens(game_board: GameBoard):
    score = 0
    for hex in game_board.hexes:
        tokens = [token.type.value for token in hex.tokens]

        # basic token scores for 1 hex configurations
        if tokens in ([4], [2]):
            score += 1
        if tokens in ([3, 4], [2, 2]):
            score += 3
        if tokens in ([3, 3, 4], [2, 2, 2]):
            score += 7
    return score

def score_grass(game_board: GameBoard):
    score = 0
    scored_grass_coordinates = []
    for hex in game_board.hexes:
        tokens = [token.type.value for token in hex.tokens]
        # this needs to repeat itself, find the entire connection of the fields
        # river one will need to do the same
        if tokens == [1] and hex.coordinates not in scored_grass_coordinates:
            grass_tokens = [hex]
            scored_grass_coordinates.append(hex.coordinates)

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
    score = 0
    for hex in game_board.hexes:
        tokens = [token.type.value for token in hex.tokens]

        # score for 'houses'
        if tokens in ([2, 5], [5, 5], [3, 5]):
            neighbor_types = []
            for neighbor in hex.neighbors:
                if neighbor.tokens.type.value not in neighbor_types:
                    neighbor_types.append(neighbor.tokens.type.value)
            if len(neighbor_types) >= 3:
                score += 5
    return score

def score_river(game_board: GameBoard):
    score = 0
    longest_river = 0
    for hex in game_board.hexes:
        tokens = [token.type.value for token in hex.tokens]

        # Score the river using coordinate distances apart

        if tokens == [0]:
            water_coordinates = [hex.coordinates]
            water_tokens = [hex]
            for water_token in water_tokens:
                for neighbor in water_token.neighbors:
                    if neighbor.type.value == [0] and neighbor.coordinates not in water_coordinates:
                        water_tokens.append(neighbor)
                        water_coordinates.append(neighbor.coordinates)
                    water_tokens.remove(water_token)

            for coords1 in water_coordinates:
                for coords2 in water_coordinates:
                    distance_apart = abs(coords1[0] - coords2[0]) + abs(coords1[1] - coords2[1])
                    longest_river = max(longest_river, distance_apart)
                    river_pair = (coords1, coords2)

        if longest_river == 2:
            return 2
        elif longest_river == 3:
            return 5
        elif longest_river == 4:
            return 8
        elif longest_river == 5:
            return 11
        elif longest_river == 6:
            return 15
        elif longest_river >= 7:
            return  15 + ((longest_river - 6) * 4)
        else:
            return 0

def score_incomplete_cards(player: Player):
    score = 0
    for card in player.uncompleted_cards:
        total_cubes = len(card.point_values)
        remaining_cubes = len(card.animal_cubes)
        add_score = card.point_values[total_cubes - remaining_cubes]
        score += add_score
    return score

def score_complete_cards(player: Player):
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
