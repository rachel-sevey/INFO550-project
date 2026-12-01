'''
This file will contain code for performing your comparisons. It should perform (or have a setting that lets us perform) ***ALL*** your comparisons when run. 
We recommend adding the ability to run a subset of the comparisons for testing purposes (as illustrated below). 
'''
import problems as prb
import algorithms as alg

TOP_5_WEIGHTS = [1.0, 0.4794, 0.1392, 0.5394, -0.2013, 0.4842, -0.0639, 0.3961, -0.1617]
TOP_100_WEIGHTS = [1.0, 0.4434, 0.1062, 0.5069, -0.2239, 0.4698, -0.0460, 0.4161, -0.1609]

def run_games(player_0, player_1):
    score = []
    games = 500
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

comps = [[alg.Minimax(depth=1), alg.Minimax(depth=2)], #Depth comparison
         [alg.Minimax(depth=2), alg.Minimax(depth=3)],
         [alg.Minimax(depth=3), alg.Minimax(depth=4)],
         [alg.Minimax(depth=2, weights=TOP_5_WEIGHTS), alg.Minimax(depth=2)], #Weight comparison
         [alg.Minimax(depth=3, weights=TOP_5_WEIGHTS), alg.Minimax(depth=3)],
         [alg.Minimax(depth=4, weights=TOP_5_WEIGHTS), alg.Minimax(depth=4)],
         [alg.Minimax(depth=1, weights=TOP_5_WEIGHTS), alg.Minimax(depth=2)], #Weight replacement for depth comparison
         [alg.Minimax(depth=2, weights=TOP_5_WEIGHTS), alg.Minimax(depth=3)],
         [alg.Minimax(depth=3, weights=TOP_5_WEIGHTS), alg.Minimax(depth=4)],
         [alg.Minimax(depth=3, weights=TOP_5_WEIGHTS), alg.Minimax(depth=3, weights=TOP_100_WEIGHTS)], #Two weight options comparison
         [alg.Minimax(depth=2), alg.MostMarbsToStore()], #Greedy agent comparison
         [alg.Minimax(depth=3), alg.MostMarbsToStore()]
 ] 

compsToRun = [0,3,7] #This runs 1. A depth comparison (same weights), 2. A comparison between new/old weights (same depth), and 3. A test to see if new weights at depth n can beat old weights at depth n+1
#compsToRun = list(range(0,len(comps))) #THIS RUNS ALL COMPARISONS, TAKES A LONG TIME
for i in compsToRun:
   run_games(comps[i][0], comps[i][1])