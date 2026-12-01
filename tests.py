import problems as prb
import algorithms as alg

def run_games(player_0, player_1):
    score = []
    games = 2000
    tot_marbs_0 = 0
    tot_marbs_1 = 0

    for i in range(int(games/2)):
        demoMancala = prb.Game(prb.Mancala(), player_0, player_1, verbose = False)
        winner, marbs_0, marbs_1 = demoMancala.playGame()
        score.append(winner)
        tot_marbs_0 += marbs_0
        tot_marbs_1 += marbs_1
        #Swap to remove first-player effect
        demoMancala_switch = prb.Game(prb.Mancala(), player_1, player_0, verbose = False)
        winner, marbs_0, marbs_1 = demoMancala_switch.playGame()
        if winner == -1: #Tie, no swap necessary
            score.append(winner)
        else:
            winner = abs(winner - 1)
            score.append(winner)
        tot_marbs_0 += marbs_1
        tot_marbs_1 += marbs_0

    print(f"{player_0} won {score.count(0)} times")
    print(f"{player_1} won {score.count(1)} times")
    print(f"Agents tied {score.count(-1)} times")
    print(f"Average marbles won by {player_0}: {tot_marbs_0 / games}")
    print(f"Average marbles won by {player_1}: {tot_marbs_1 / games}")

#genetic = alg.GeneticAlgo()
#genetic.run_algo()

#player_0 = alg.Minimax(depth=2, weights=[1.0, 0.4794, 0.1392, 0.5394, -0.2013, 0.4842, -0.0639, 0.3961, -0.1617])
#player_1 = alg.Minimax(depth=2)
#run_games(player_0, player_1)

#player_0 = alg.Minimax(depth=3, weights=[1.0, 0.4794, 0.1392, 0.5394, -0.2013, 0.4842, -0.0639, 0.3961, -0.1617])
#player_1 = alg.Minimax(depth=3)
#run_games(player_0, player_1)

#player_0 = alg.Minimax(depth=4, weights=[1.0, 0.4794, 0.1392, 0.5394, -0.2013, 0.4842, -0.0639, 0.3961, -0.1617])
#player_1 = alg.Minimax(depth=4)
#run_games(player_0, player_1)

player_0 = alg.Minimax(depth=2, weights=[1.0, 0.4794, 0.1392, 0.5394, -0.2013, 0.4842, -0.0639, 0.3961, -0.1617])
player_1 = alg.Minimax(depth=3)
run_games(player_0, player_1)

player_0 = alg.Minimax(depth=1, weights=[1.0, 0.4794, 0.1392, 0.5394, -0.2013, 0.4842, -0.0639, 0.3961, -0.1617])
player_1 = alg.Minimax(depth=2)
run_games(player_0, player_1)

player_0 = alg.Minimax(depth=3, weights=[1.0, 0.4794, 0.1392, 0.5394, -0.2013, 0.4842, -0.0639, 0.3961, -0.1617])
player_1 = alg.Minimax(depth=4)
run_games(player_0, player_1)

#player_0 = alg.Minimax(depth=2)
#player_1 = alg.Minimax(depth=3)
#run_games(player_0, player_1)

#player_0 = alg.Minimax(depth=3)
#player_1 = alg.Minimax(depth=4)
#run_games(player_0, player_1)

#player_0 = alg.Minimax(depth=1)
#player_1 = alg.Minimax(depth=2)
#run_games(player_0, player_1)

#player_0 = alg.Minimax(depth=3, weights=[1.0, 0.4434, 0.1062, 0.5069, -0.2239, 0.4698, -0.0460, 0.4161, -0.1609])
#player_1 = alg.Minimax(depth=3, weights=[1.0, 0.4794, 0.1392, 0.5394, -0.2013, 0.4842, -0.0639, 0.3961, -0.1617])
#run_games(player_0, player_1)

