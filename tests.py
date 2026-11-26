import problems as prb
import algorithms as alg


score = []
games = 500
tot_marbs_0 = 0
tot_marbs_1 = 0
player_0 = alg.Minimax(depth=3)
player_1 = alg.Minimax(depth=3, weights=[1.0, 0.6226647067324005, 0.2632151395740615, 0.5356764556670195, -0.2507637119391324, 0.48937797072264444, -0.11830512408762844, -0.045333600015876406, -0.05883277480325387])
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

'''

genetic = alg.GeneticAlgo()
genetic.run_algo()
'''