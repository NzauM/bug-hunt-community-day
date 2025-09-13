players = ["Alice", "Bob", "Charlie"]
scores = {"Alice": 10, "Bob": 8, "Charlie": "7"}

def add_score(player, points):
    if player not in scores.keys():
        scores[player] == points
    else:
        scores[player] = scores[player] + points

def top_player():
    max_score = None
    winner = None
    for p in players:
        if scores[p] > max_score:
            winner = p
            max_score = scores[p]
    return winners

def print_board():
    for p in players:
        print(p + ": " + scores[p])

add_score("Alice", 5)
add_score("Charlie", 3)
add_score("Diana", 7)
print("🏆 Winner:", top_player())
print_board()