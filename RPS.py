def player(prev_play, opponent_history=[]):
    if prev_play != "":
        opponent_history.append(prev_play)

    guess = "R"

    if len(opponent_history) > 2:
        last_two = opponent_history[-2:]
        patterns = {}

        for i in range(len(opponent_history) - 2):
            pattern = opponent_history[i:i+2]
            next_move = opponent_history[i+2]

            if pattern == last_two:
                if next_move in patterns:
                    patterns[next_move] += 1
                else:
                    patterns[next_move] = 1

        if patterns:
            guess = max(patterns, key=patterns.get)

    return {"R": "P", "P": "S", "S": "R"}[guess]
