import problems as prb
import algorithms as alg

'''
This file will contain the code needed to run a demonstration of your project. 

For the progress report, it should contain code that shows a brief demonstration of random agents attempting to solve each problem. 

For the final report, it should contain code that shows a brief demonstration of each algorithm attempting to solve each problem. 

In both cases, to make sure we can grade these all in time, please ensure that each demonstration is just long enough to show some
meaningful behavior. If your problem is chess playing, for example, you might show 5 moves from each player, where one player uses one 
algorithm and one player uses another. If your problem is snake, you might show game long enough for the player to eat two apples or die
(whichever comes first).
'''
#print("Random Agents playing")
#demoMancala = prb.Game(prb.Mancala(), alg.RandomAgent(),alg.RandomAgent())
#demoMancala.playGame()

#Initial minimax algorithm vs random agent, no genetically-optimized evaluation function

print("Simple Minimax depth 3 (no optimized eval func) (bottom of board) playing against Optimized Minimax depth 3 (genetically-optimized evaluation function) (top of board)")
demoMancala = prb.Game(prb.Mancala(), alg.Minimax(depth=3),alg.Minimax(depth=3, weights=[1.0, 0.4794, 0.1392, 0.5394, -0.2013, 0.4842, -0.0639, 0.3961, -0.1617]))
demoMancala.playGame()


