'''
This file will contain implementations of each algorithm/agent type.
'''
import random
import sys
import math
import numpy as np
import problems as prb
import matplotlib.pyplot as plt

class RandomAgent:
  def __str__(self):
    return "Random Agent"
  def getMove(self, problem):
    moves = problem.getLegalMoves(problem.turn)
    return moves[random.randrange(len(moves))]
  
class BiggestPot: #Picks the biggest pot 
  def __str__(self):
      return "Biggest Pot"
  def getMove(self, problem):
    moves = problem.getLegalMoves(problem.turn)
    #print(f"Set of moves: {moves}")
    biggest_pot = 0
    loc = 0
    for m in moves:
      if problem.state[m] > biggest_pot:
        biggest_pot = problem.state[m]
        loc = m
        #print(f"Biggest pot: {biggest_pot}")
    return loc

class ExtraMove: #Prioritizes earning another turn, searches depth 1
  def __str__(self):
        return "Extra Move Agent"
  def getMove(self, problem):
    moves = problem.getLegalMoves(problem.turn)
    #print(f"Set of moves: {moves}")
    for m in moves:
      state_copy = problem.state.copy()
      state, extraMove, turn =  problem.getSuccessor(m, problem.turn, state_copy)
      if extraMove == True:
          #print(f"Extra move: {m}")
          return m
    return moves[random.randrange(len(moves))]

class MostMarbsToStore: #Counts the difference between the store after a move, so prioritizes capture of opponents marbs
  def __str__(self):
        return "Most Marbs to Store"
  def getMove(self, problem):
    moves = problem.getLegalMoves(problem.turn)
    store_diff = 0
    loc = None
    #print(f"Set of moves: {moves}")
    for m in moves:
      original_state = problem.state.copy()
      state_copy = problem.state.copy()
      state, extraMove, turn =  problem.getSuccessor(m, problem.turn, state_copy)
      if problem.turn == 0:
        marbs_moved = state[6] - original_state[6]
      if problem.turn == 1:
        marbs_moved = state[13] - original_state[13]
      if marbs_moved > store_diff:
        store_diff = marbs_moved
        loc = m
    if loc is not None:
        return loc
    return moves[random.randrange(len(moves))]

class Human:
    def __str__(self):
      return "Human"
    def getMove(self, problem):
      moves = problem.getLegalMoves(problem.turn)
      m = int(input("Please choose your move by entering an integer from 0 to 5: "))
      if m in moves:
        return m
      else: 
        print("Invalid, choosing a random move")
        return moves[random.randrange(len(moves))]

class Minimax:
    def __init__(self, depth = 2, weights = [1.0, 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]):
      self.end_depth = depth
      self.weights = weights

    def __str__(self):
      return f"Minimax (depth {self.end_depth})"
    
    def getMove(self, problem):
      player_to_max = problem.turn #Figure out which side we're on (that we want to max)
      turn = problem.turn #Use this to take turns

      current_depth = 1
      alpha = -math.inf
      beta = math.inf

      state = problem.state.copy()
      moves = problem.getLegalMoves(turn, state)

      #First turns for each player are picked randomly so outcomes not so deterministic
      if problem.ticks <= 1:
        return moves[random.randrange(len(moves))]

      best_move = moves[random.randrange(len(moves))] #Start with random valid so it doesn't default to invalid 0 if nothing is found
      max_utility = -math.inf
      for m in moves:
        state_copy = state.copy()
        new_state, extraMove, new_turn =  problem.getSuccessor(m, turn, state_copy)
        #Call min unless extraMove
        if extraMove == True:
          utility = (self.maxValue(problem, new_state, player_to_max, new_turn, current_depth - 1, alpha, beta))
        else:
          utility = (self.minValue(problem, new_state, player_to_max, new_turn, current_depth, alpha, beta))
        alpha = max(alpha, utility)
        if utility > max_utility:
          max_utility = utility
          best_move = m
      return best_move

    def maxValue(self, problem, state, player_to_max, turn, current_depth, alpha, beta):
      if problem.isTerminal(state) == True:
        winner = problem.getWinner(state)
        #See if we're the winner
        if winner == player_to_max:
           return math.inf
        elif winner == abs(player_to_max-1):
           return -math.inf
        else: return 0

      #Not terminal, check depth
      if current_depth >= self.end_depth:
        return self.getUtility(state, player_to_max, self.weights)

      #Not at depth limit, run more recursion
      moves = problem.getLegalMoves(turn, state)
      
      current_depth +=1
      for m in moves:
        state_copy = state.copy()
        new_state, extraMove, new_turn =  problem.getSuccessor(m, turn, state_copy)

        if extraMove == True:
          utility = (self.maxValue(problem, new_state, player_to_max, new_turn, current_depth - 1, alpha, beta)) #Extra move doesn't count
        else:
          utility = (self.minValue(problem, new_state, player_to_max, new_turn, current_depth, alpha, beta))

        alpha = max(utility, alpha)
        if alpha >= beta:
          return alpha
      return alpha
       
    def minValue(self, problem, state, player_to_max, turn, current_depth, alpha, beta):
      if problem.isTerminal(state) == True:
        winner = problem.getWinner(state)
        #See if the other player won
        if winner == player_to_max:
           return math.inf
        elif winner == abs(player_to_max-1):
           return -math.inf
        else: return 0

      #Not terminal, check depth
      if current_depth >= self.end_depth:
        return self.getUtility(state, player_to_max, self.weights)


      #Not at depth limit, run more recursion
      moves = problem.getLegalMoves(turn, state)
      current_depth +=1
      for m in moves:
        state_copy = state.copy()
        new_state, extraMove, new_turn =  problem.getSuccessor(m, turn, state_copy)
        if extraMove == True:
          utility = (self.minValue(problem, new_state, player_to_max, new_turn, current_depth - 1, alpha, beta)) #Extra move doesn't count
        else:
          utility = (self.maxValue(problem, new_state, player_to_max, new_turn, current_depth, alpha, beta))
        beta = min(utility, beta)
        if beta <= alpha:
           return beta
      return beta

    def getUtility(self, state, player_to_max, weights):
        my_side = [0,1,2,3,4,5]
        other_side = [7,8,9,10,11,12]
        store = 6
        other_store = 13
        if player_to_max == 1:
          my_side = [7,8,9,10,11,12]
          other_side = [0,1,2,3,4,5]
          store = 13
          other_store = 6

        my_store = state[store]
        other_store = state[other_store]

        #Total marbles on my side
        my_tot_marbs = sum(state[my_side])
        
        #Potential extra turns
        extra_turn_potential = 0
        for spot in my_side:
          if state[spot] == store - spot:
            extra_turn_potential += 1

        #Average marbles in each 
        average_marbs = 0
        total = sum(state[my_side])
        pits_with_marbs = np.count_nonzero(state[my_side])
        if pits_with_marbs > 0:
          average_marbs = total / pits_with_marbs

        #Empty spots that I can get to
        accessible_empty_spots = 0
        for spot in my_side:
          if state[spot] == 0:
            for other_spot in my_side:
              if state[other_spot] == spot - other_spot: #Right distance away
                accessible_empty_spots += 1

        #How many total empty pits
        empty_spots = 0
        for spot in my_side:
          if state[spot] == 0:
            empty_spots += 1

        #Largest pit
        largest_pit = max(state[my_side])

        #How many of my marbles could they capture
        capture_risk_count = 0
        for spot in other_side:
          if state[spot] == 0:
            for other_spot in other_side:
              if state[other_spot] == spot - other_spot: #Right distance away
                my_spot = 12 - spot
                capture_risk_count += state[my_spot]

        utility = my_store * weights[0] \
          - other_store * weights[1] \
            + my_tot_marbs * weights[2] \
              + extra_turn_potential * weights[3] \
                + average_marbs * weights[4] \
                  + accessible_empty_spots * weights[5] \
                    + empty_spots * weights[6] \
                      + largest_pit * weights[7] \
                        - capture_risk_count * weights[8]

        return utility

class GeneticAlgo:
  def __init__(self, verbose=True):
    self.verbose = verbose
    self.POP_SIZE = 300
    self.GENERATIONS = 30
    self.MUTATION_PROB = 0.15 #Mutation happens after the bottom half is discarded, before recomb, so this rate is halved. 
    self.X_MIN = -0.2
    self.X_MAX = 0.7
    self.BEST_FITNESS_HISTORY = []
    self.AVG_FITNESS_HISTORY = []
    self.ALL_FITNESS_HISTORY = []
    self.NUM_WEIGHTS_NEEDED = 9
    rng = np.random.default_rng(27)
    chroms = []
    for i in range(self.POP_SIZE):
      chroms.append(rng.uniform(self.X_MIN, self.X_MAX, self.NUM_WEIGHTS_NEEDED).tolist())
      chroms[i][0] = 1.0
    self.chroms = chroms


  def get_fitness(self, chrom, opponents):
    score = []
    games = 50
    tot_marbs_0 = 0
    tot_marbs_1 = 0
  
    #opposing_players = [Minimax(depth=4), Minimax(depth=3, weights=opponents[0]), Minimax(depth=3, weights=opponents[1])]
    opposing_players = [Minimax(depth=2)]
    
    player_0 = Minimax(depth=2, weights=chrom)
    for player_1 in opposing_players:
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
    avg_marbs_won = (tot_marbs_0 - tot_marbs_1) / games
    games_won = score.count(0)
    return games_won + avg_marbs_won #Fitness depends on both, avg marbs won is a way to measure partial improvement

  def selection(self, generation, opponents):
    fitness_scores = []
    for chrom in self.chroms:
      fitness = self.get_fitness(chrom, opponents)
      fitness_scores.append(fitness)

    #For graphing
    self.BEST_FITNESS_HISTORY.append(np.max(fitness_scores))
    self.AVG_FITNESS_HISTORY.append(np.mean(fitness_scores))
    for i in fitness_scores:
      self.ALL_FITNESS_HISTORY.append((generation, i))

    #Keep the top half each round
    indices_best_fitness = np.argsort(fitness_scores)[::-1]
    top_chroms = []
    count_third = len(self.chroms) // 3
    for i in range(count_third):
      top_chroms.append(self.chroms[indices_best_fitness[i]])

    return top_chroms, indices_best_fitness

  def recombination(self):
    chroms_needed = self.POP_SIZE - len(self.chroms)
    parents = list(self.chroms)
    children = []

    #Pick two random parents and random cut spot, make a baby
    for _ in range(chroms_needed):
      cut_spot = random.randint(1, self.NUM_WEIGHTS_NEEDED - 2)
      parent_1, parent_2 = random.sample(parents, 2)
      children.append(parent_1[:cut_spot] + parent_2[cut_spot:])
    self.chroms = parents + children

  def mutation(self, generation, indices_best_fitness):
    print(indices_best_fitness) #No mutation on the best-performing chroms
    print('\n\n')

    #mutate_number = int(len(self.chroms) * self.MUTATION_PROB)
    #mutation_indices = random.sample(range(len(self.chroms)), k = mutate_number)
    #print("TO MUTATE:", mutation_indices)
    #for chrom_index in mutation_indices:
      #if chrom_index not in indices_best_fitness: #Lowers mutation probability a bit, but not a big deal for large samples
    #chroms_copy = self.chroms.copy()
    #chrom_count = len(self.chroms) - 1
    #self.chroms.extend(chroms_copy)
    #for chrom in self.chroms[chrom_count:]:
      #chrom = self.chroms[chrom_index]
    #  added_weight = random.randint(-20, 30) / 1000
    #  mut_spot = random.randint(1, self.NUM_WEIGHTS_NEEDED - 1)
    #  chrom[mut_spot] += added_weight

    mutants = [chrom.copy() for chrom in self.chroms]
    percent_done = generation / self.GENERATIONS
    for chrom in mutants:
      added_weight = (random.randint(-100, 100) / 1000) * max(1 - percent_done, 0.3) #More mutation in the first 2/3
      mut_spot = random.randint(1, self.NUM_WEIGHTS_NEEDED - 1)
      chrom[mut_spot] += added_weight
    self.chroms.extend(mutants)

  def graph_fitness(self):
    gen, fit = zip(*self.ALL_FITNESS_HISTORY)
    
    plt.scatter(gen, fit, alpha = 0.2, color = 'gray')

    plt.plot(self.BEST_FITNESS_HISTORY, marker = 'o', color = 'blue', label = 'best fitness')
    plt.plot(self.AVG_FITNESS_HISTORY, marker = 'o', color = 'red', label = 'average fitness')

    plt.title("Fitness scores at each generation")
    plt.xlabel("Generation")
    plt.ylabel("Fitness")
    plt.legend()

    plt.tight_layout()
    plt.savefig("Evol_fitness.jpg")
    return None

  def run_algo(self):
    #Three opponents that make slightly different decisions, to avoid overfitting
    #Initial moves are random
    #Fourth opponent is Minimax depth 4, original eval funct [1,1,0...0]
    opponents = [[1.0, 0.05, 0.05, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1], 
                 [1.0, 0.1, 0.1, 0.2, 0.2, 0.2, 0.2, 0.2, 0.2], 
                 [1.0, 0.1, 0.1, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5]] 
    for generation in range(self.GENERATIONS):
      #opponents = random.sample(self.chroms, 3)
      self.chroms, indices_best_fitness = self.selection(generation, opponents)
      #print(self.chroms)
      self.mutation(generation, indices_best_fitness[:10])

      self.recombination()

    self.chroms, indices_best_fitness = self.selection(generation, opponents)
    print(f"TOP WEIGHTS: {self.chroms[0]}")  
    print(f"SECOND PLACE: {self.chroms[1]}")  
    print(f"THIRD PLACE: {self.chroms[2]}")  
    print(f"FOURTH PLACE: {self.chroms[3]}") 
    print(f"FIFTH PLACE: {self.chroms[4]}") 
    print(self.chroms)
    self.graph_fitness()
    return None


  
      
