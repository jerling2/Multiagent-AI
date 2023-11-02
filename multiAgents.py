# multiAgents.py
# --------------
# Licensing Information:  You are free to use or extend these projects for
# educational purposes provided that (1) you do not distribute or publish
# solutions, (2) you retain this notice, and (3) you provide clear
# attribution to UC Berkeley, including a link to http://ai.berkeley.edu.
# 
# Attribution Information: The Pacman AI projects were developed at UC Berkeley.
# The core projects and autograders were primarily created by John DeNero
# (denero@cs.berkeley.edu) and Dan Klein (klein@cs.berkeley.edu).
# Student side autograding was added by Brad Miller, Nick Hay, and
# Pieter Abbeel (pabbeel@cs.berkeley.edu).


from util import manhattanDistance
from game import Directions
import random, util
from math import sqrt

from game import Agent

class ReflexAgent(Agent):
    """
    A reflex agent chooses an action at each choice point by examining
    its alternatives via a state evaluation function.

    The code below is provided as a guide.  You are welcome to change
    it in any way you see fit, so long as you don't touch our method
    headers.
    """


    def getAction(self, gameState):
        """
        You do not need to change this method, but you're welcome to.

        getAction chooses among the best options according to the evaluation function.

        Just like in the previous project, getAction takes a GameState and returns
        some Directions.X for some X in the set {NORTH, SOUTH, WEST, EAST, STOP}
        """
        # Collect legal moves and successor states
        legalMoves = gameState.getLegalActions()

        # Choose one of the best actions
        scores = [self.evaluationFunction(gameState, action) for action in legalMoves]
        bestScore = max(scores)
        bestIndices = [index for index in range(len(scores)) if scores[index] == bestScore]
        chosenIndex = random.choice(bestIndices) # Pick randomly among the best

        "Add more of your code here if you want to"

        return legalMoves[chosenIndex]
    
    def euclidianDistance(self, pos1, pos2):
        x1,y1 = pos1
        x2, y2 = pos2
        return sqrt((x2 - x1)**2 + (y2 - y1)**2)


    def foodHeuristic(self, foodGrid, capsules, position, walls):
        """
        Determines the proximity of the location to the nearest food pellet
        """
        if not foodGrid:
            raise("Only call this function when there are pellets left on the map.")
        
        foodLocations = foodGrid.asList()
        foodLocations += capsules

        # Find the closest food to pacman using Manhattan distance (lower is better)
        foodHeuristic = float("inf")
        for foodLocation in foodLocations:
            manhattanFoodDistance = manhattanDistance(position, foodLocation)
            euclidianFoodDistance = self.euclidianDistance(position, foodLocation)
            punishment = self.wallPunishment(position, foodLocation, walls)
            totalCost = manhattanFoodDistance + punishment + euclidianFoodDistance
            if foodHeuristic > totalCost:
                foodHeuristic = totalCost
        
        return foodHeuristic
    
    def wallPunishment(self, pos1, pos2, walls):
        """
        This penalizes the cost if the manhattan distance runs into the wall
        """
        x1, y1 = pos1
        x2, y2 =pos2
        # Determine the direction along the x-axis
        x_direction = 1 if x2 > x1 else -1
        # Determine the direction along the y-axis
        y_direction = 1 if y2 > y1 else -1

        wall_in_x, wall_in_y = False, False

        # Move along the x-axis
        for x in range((x1 + x_direction), (x2 + x_direction), x_direction):
            if walls[x][y1]:
                wall_in_x = True
            if walls[x][y2]:
                wall_in_y = True

        # Move along the y-axis
        for y in range((y1 + y_direction), (y2+ y_direction), y_direction):
            if walls[x2][y]:
                wall_in_x = True
            if walls[x1][y]:
                wall_in_y = True

        return 2 if wall_in_y and wall_in_x else 0

    
    
    def proximityToGhosts(self, ghostLocations, position):
        """
        Determine the proximity of the location to the nearest non-scared ghost
        """
        if not ghostLocations:
            return 0
        
        # Find the closest ghost to pacman using Manhattan distance
        closestGhostDistance = float("-inf")
        for ghostLocation in ghostLocations:
            currentGhostDistance = manhattanDistance(position, ghostLocation)
            if currentGhostDistance > closestGhostDistance:
                closestGhostDistance = currentGhostDistance

        return closestGhostDistance
        
   

    def foodHeuristic(self, foodGrid, capsules, position, walls):
        """
        Determines the proximity of the location to the nearest food pellet
        """
        if not foodGrid:
            raise("Only call this function when there are pellets left on the map.")
        
        foodLocations = foodGrid.asList()
        foodLocations += capsules

        # Find the closest food to pacman using Manhattan distance (lower is better)
        foodHeuristic = float("inf")
        for foodLocation in foodLocations:
            manhattanFoodDistance = manhattanDistance(position, foodLocation)
            euclidianFoodDistance = self.euclidianDistance(position, foodLocation)
            punishment = self.wallPunishment(position, foodLocation, walls)
            totalCost = manhattanFoodDistance + punishment + euclidianFoodDistance
            if foodHeuristic > totalCost:
                foodHeuristic = totalCost
        
        return foodHeuristic
    
    def euclidianDistance(self, pos1, pos2):
        x1,y1 = pos1
        x2, y2 = pos2
        return sqrt((x2 - x1)**2 + (y2 - y1)**2)
    
    def wallPunishment(self, pos1, pos2, walls):
        """
        This penalizes the cost if the manhattan distance runs into the wall
        """
        x1, y1 = pos1
        x2, y2 = pos2
        # Determine the direction along the x-axis
        x_direction = 1 if x2 > x1 else -1
        # Determine the direction along the y-axis
        y_direction = 1 if y2 > y1 else -1

        wall_in_x, wall_in_y = False, False

        # Move along the x-axis
        for x in range((x1 + x_direction), (x2 + x_direction), x_direction):
            if walls[x][y1]:
                wall_in_x = True
            if walls[x][y2]:
                wall_in_y = True

        # Move along the y-axis
        for y in range((y1 + y_direction), (y2+ y_direction), y_direction):
            if walls[x2][y]:
                wall_in_x = True
            if walls[x1][y]:
                wall_in_y = True

        return 2 if wall_in_y and wall_in_x else 0

    
    
    def proximityToGhosts(self, ghostLocations, position):
        """
        Determine the proximity of the location to the nearest non-scared ghost
        """
        if not ghostLocations:
            return 0
        
        # Find the closest ghost to pacman using Manhattan distance
        closestGhostDistance = float("-inf")
        for ghostLocation in ghostLocations:
            currentGhostDistance = manhattanDistance(position, ghostLocation)
            if currentGhostDistance > closestGhostDistance:
                closestGhostDistance = currentGhostDistance

        return closestGhostDistance
        
   

    def evaluationFunction(self, currentGameState, action):
        """
        Design a better evaluation function here.

        The evaluation function takes in the current and proposed successor
        GameStates (pacman.py) and returns a number, where higher numbers are better.

        The code below extracts some useful information from the state, like the
        remaining food (newFood) and Pacman position after moving (newPos).
        newScaredTimes holds the number of moves that each ghost will remain
        scared because of Pacman having eaten a power pellet.

        Print out these variables to see what you're getting, then combine them
        to create a masterful evaluation function.
        """

        # NOTE: This scores Q1 4/4 but it doesn't account for scaredTimers, so pacman has random pauses where he just stands there, menacingly

        successorGameState = currentGameState.generatePacmanSuccessor(action)
        currentPosition = currentGameState.getPacmanPosition()
        successorPosition = successorGameState.getPacmanPosition()
        walls = currentGameState.getWalls()
        score = 0

        # Compare the location of food.
        currentFood = currentGameState.getFood()
        successorFood = successorGameState.getFood()
        currentCapsules = currentGameState.getCapsules()

        maxReward = manhattanDistance((0,0), (currentGameState.data.layout.width, currentGameState.data.layout.height))

        # First, check to see if a food pellet was consumed by the action
        # NOTE This doesn't account for capsules. Can append them for performance

        if len(successorFood.asList()) < len(currentFood.asList()):
            successorFoodHeuristic = 0

        # If not, see how close each of the states are to eating a pellet
        else:
            successorFoodHeuristic = self.foodHeuristic(successorFood, currentCapsules, successorPosition, walls)
        score += maxReward - successorFoodHeuristic


        # # Compare the location of ghosts.
        currentGhostStates = currentGameState.getGhostStates()
        successorGhostStates = successorGameState.getGhostStates()

        currentGhostLocations = [ghostState.getPosition() for ghostState in currentGhostStates]
        successorGhostLocations = [ghostState.getPosition() for ghostState in successorGhostStates]

        # # How close are we to the ghosts before we move?
        currentProximityToGhosts = self.proximityToGhosts(currentGhostLocations, currentPosition)
        # # How close are we after?
        successsorProximityToGhosts = self.proximityToGhosts(successorGhostLocations, successorPosition)

        # If this move will take us closer to ghosts, that's worse (but not really that much worse)
        if successsorProximityToGhosts > currentProximityToGhosts:
            score -= 2
        # If this move takes us within 2 squares, that's pretty bad
        if successsorProximityToGhosts <= 2:
            score -= 20
        # If this move kills us, this is abysmal
        if successsorProximityToGhosts == 0:
            score -= 9999
        

        # Finally, add the actual game score 
        score += successorGameState.getScore()

        return score

def scoreEvaluationFunction(currentGameState):
    """
    This default evaluation function just returns the score of the state.
    The score is the same one displayed in the Pacman GUI.

    This evaluation function is meant for use with adversarial search agents
    (not reflex agents).
    """
    return currentGameState.getScore()

class MultiAgentSearchAgent(Agent):
    """
    This class provides some common elements to all of your
    multi-agent searchers.  Any methods defined here will be available
    to the MinimaxPacmanAgent, AlphaBetaPacmanAgent & ExpectimaxPacmanAgent.

    You *do not* need to make any changes here, but you can if you want to
    add functionality to all your adversarial search agents.  Please do not
    remove anything, however.

    Note: this is an abstract class: one that should not be instantiated.  It's
    only partially specified, and designed to be extended.  Agent (game.py)
    is another abstract class.
    """

    def __init__(self, evalFn = 'scoreEvaluationFunction', depth = '2'):
        self.index = 0 # Pacman is always agent index 0
        self.evaluationFunction = util.lookup(evalFn, globals())
        self.depth = int(depth)

class MinimaxAgent(MultiAgentSearchAgent):
    """
    Your minimax agent (question 2)
    """

    def getAction(self, gameState):
        """
        Returns the minimax action from the current gameState using self.depth
        and self.evaluationFunction.
        """

        pacmanIndex = 0

        def maxValue(state, depth):

            # Base Case: depth or leaf node is reached
            if state.isWin() or state.isLose() or (depth == self.depth):
                return self.evaluationFunction(state)
            value = float("-inf")

            # Find the maximum value out of the actions the ghost will take
            for action in state.getLegalActions(pacmanIndex):
                ghostSuccessorState = minValue(state.generateSuccessor(pacmanIndex, action), depth, 1)
                value = max(value, ghostSuccessorState)

            return value
        
        def minValue(state, depth, ghostIndex):

            # Base Case: depth or leaf node is reached
            if state.isWin() or state.isLose() or (depth == self.depth):
                return self.evaluationFunction(state)
            value = float("inf")

            for action in state.getLegalActions(ghostIndex):

                # Find the minimum value of the actions pacman will take if this is the last ghost agent
                if ghostIndex == gameState.getNumAgents() - 1:
                    pacmanSuccessorState = maxValue(state.generateSuccessor(ghostIndex, action), depth + 1)
                    value = min(value, pacmanSuccessorState)

                # Find the minimum value of the actions other ghost agents will take
                else:
                    ghostSuccessorState =  minValue(state.generateSuccessor(ghostIndex, action), depth, ghostIndex + 1)
                    value = min(value,ghostSuccessorState)

            return value
        
        legalActions = gameState.getLegalActions(pacmanIndex)
        bestAction = None
        bestValue = float("-inf")

        # We start with the inital legal actions pacman can take, and begin the recursive call of the minimax tree.
        for action in legalActions:
            value =  minValue(gameState.generateSuccessor(pacmanIndex, action), pacmanIndex, 1)
            if value > bestValue:
                bestValue = value
                bestAction = action

        return bestAction
        
        

class AlphaBetaAgent(MultiAgentSearchAgent):
    """
    Your minimax agent with alpha-beta pruning (question 3)
    """
    

    def getAction(self, gameState):
        """
        Returns the minimax action from the current gameState using self.depth
        and self.evaluationFunction.
        """

        pacmanIndex = 0

        def maxValue(state, depth, alpha, beta):

            # Base Case: depth or leaf node is reached
            if state.isWin() or state.isLose() or (depth == self.depth):
                return self.evaluationFunction(state)
            value = float("-inf")

            # Find the maximum value out of the actions the ghost will take
            for action in state.getLegalActions(pacmanIndex):
                ghostSuccessorState = minValue(state.generateSuccessor(pacmanIndex, action), depth, 1, alpha, beta)
                value = max(value, ghostSuccessorState)
                if value > beta:
                    return value
                alpha = max(alpha, value)
            return value
        
        def minValue(state, depth, ghostIndex, alpha, beta):

            # Base Case: depth or leaf node is reached
            if state.isWin() or state.isLose() or (depth == self.depth):
                return self.evaluationFunction(state)
            value = float("inf")

            for action in state.getLegalActions(ghostIndex):

                # Find the minimum value of the actions pacman will take if this is the last ghost agent
                if ghostIndex == gameState.getNumAgents() - 1:
                    pacmanSuccessorState = maxValue(state.generateSuccessor(ghostIndex, action), depth + 1, alpha, beta)
                    value = min(value, pacmanSuccessorState)
                    if value < alpha:
                        return value
                    
                # Find the minimum value of the actions other ghost agents will take
                else:
                    ghostSuccessorState =  minValue(state.generateSuccessor(ghostIndex, action), depth, ghostIndex + 1, alpha, beta)
                    value = min(value,ghostSuccessorState)
                    if value < alpha:
                        return value
                beta = min(beta, value)

            return value
        
        alpha = float("-inf")
        beta = float("inf")
        
        # This is the maximum value of the tree. 
        # We start with the inital legal actions pacman can take, and begin the recursive call of the minimax tree.
        legalActions = gameState.getLegalActions(pacmanIndex)
        for action in legalActions:
            value =  minValue(gameState.generateSuccessor(pacmanIndex, action), pacmanIndex, 1, alpha, beta)
            if value > alpha:
                alpha = value
                bestAction = action

        return bestAction
        

class ExpectimaxAgent(MultiAgentSearchAgent):
    """
      Your expectimax agent (question 4)
    """

    def getAction(self, gameState):
        """
        Returns the expectimax action using self.depth and self.evaluationFunction

        All ghosts should be modeled as choosing uniformly at random from their
        legal moves.
        """

        pacmanIndex = 0

        def maxValue(state, depth):
            # Base Case: depth or leaf node is reached
            if state.isWin() or state.isLose() or (depth == self.depth):
                return self.evaluationFunction(state)
            value = float("-inf")

            # Find the maximum value out of the actions the ghost will take
            for action in state.getLegalActions(pacmanIndex):
                ghostSuccessorState = expectedValue(state.generateSuccessor(pacmanIndex, action), depth, 1)
                value = max(value, ghostSuccessorState)

            return value
        
        def expectedValue(state, depth, ghostIndex):
            # Base Case: depth or leaf node is reached
            if state.isWin() or state.isLose() or (depth == self.depth):
                return self.evaluationFunction(state)
            value = 0

            # Calculate the probability of the ghost agent taking a specific move.
            # We are using a uniform probability which means all moves have an
            # equal chance of being picked.
            legalActions = state.getLegalActions(ghostIndex)
            if len(legalActions) != 0:
                uniformProbability = 1 / len(legalActions)
            else:
                uniformProbability = 1

            for action in state.getLegalActions(ghostIndex):
                # This is the last ghost, which means the next agent is Pacman. Pacman wants to maximize
                # its values, so we use the maxValue instead of the expectedValue.
                if ghostIndex == gameState.getNumAgents() - 1:
                    pacmanSuccessorState = maxValue(state.generateSuccessor(ghostIndex, action), depth + 1)
                    value += uniformProbability * pacmanSuccessorState

                # Find the expected value of the actions other ghost agents will take.
                else:
                    ghostSuccessorState =  expectedValue(state.generateSuccessor(ghostIndex, action), depth, ghostIndex + 1)
                    value += uniformProbability * ghostSuccessorState

            return value

        legalActions = gameState.getLegalActions(pacmanIndex)
        bestAction = None
        bestValue = float("-inf")

        # We start with the inital legal actions pacman can take, and begin the recursive call of the expectimax tree.
        for action in legalActions:
            value =  expectedValue(gameState.generateSuccessor(pacmanIndex, action), pacmanIndex, 1)
            if value > bestValue:
                bestValue = value
                bestAction = action

        return bestAction

def betterEvaluationFunction(currentGameState):
    """
    Your extreme ghost-hunting, pellet-nabbing, food-gobbling, unstoppable
    evaluation function (question 5).

    DESCRIPTION: We want to punish pacman for getting close to a non-scared
    ghost, and we want to really punish pacman for colliding with a ghost.
    We want to reward pacman for being close to capsules and to the closest
    food. 
    NOTE: we only deal with 'future' states here. So Pacman has a hard time
    finding the motivation to eat the food right in front of him. Because,
    in the future, he has already eaten it. We sort of get around this problem
    but using currentGameState.getScore. This especially helps Pacman find the
    courage of eating that scared ghost he's been chasing around.
    """
    # Grab all the relevant information about the state.
    pacmanPosition = currentGameState.getPacmanPosition()
    foodGrid = currentGameState.getFood()
    foodList = foodGrid.asList()
    ghostList = currentGameState.getGhostStates()
    capsuleList = currentGameState.getCapsules()

    # ------- Tweakable Weights ------- #
    PACMAN_FLEE_RADIUS = 5
    PACMAN_CAPSULE_DETECTION_RADIUS = 10
    PACMAN_FOOD_DETECTION_RADIUS = 10
    WEIGHTS = [1, 1, 1, 1]
    # --------------------------------- #

    ghostInfluence = 0
    for ghostState in ghostList:
        ghostPosition = ghostState.getPosition()
        distFromGhost = manhattanDistance(ghostPosition, pacmanPosition)
        # We want to reward pacman for eating capsules and chasing scared ghosts.
        if ghostState.scaredTimer > 0:
            ghostInfluence += 100
            ghostInfluence -= distFromGhost
        # We want to REALLY punish pacman from colliding with a non-scared ghost.
        if distFromGhost == 0:
            ghostInfluence = -1000
        # We want to punish pacman for being close to a non-scared ghost.
        elif distFromGhost < PACMAN_FLEE_RADIUS:
            ghostInfluence += distFromGhost - PACMAN_FLEE_RADIUS

    capsuleInfluence = 0
    for capsulePosition in capsuleList:
        distFromCapsule = manhattanDistance(capsulePosition, pacmanPosition)
        # We want to reward pacman for being close to a capsule.
        if distFromCapsule < PACMAN_CAPSULE_DETECTION_RADIUS:
            capsuleInfluence += -1 * (distFromCapsule - PACMAN_CAPSULE_DETECTION_RADIUS)
  
    foodInfluence = 0
    minFoodDist = float("inf")
    for foodPosition in foodList:
        distFromFood = manhattanDistance(foodPosition, pacmanPosition)
        if minFoodDist > distFromFood:
            minFoodDist = distFromFood
        # We want to reward pacman for being close to the closest food.
        foodInfluence = -1 * (minFoodDist - PACMAN_FOOD_DETECTION_RADIUS)

    totalScore = ghostInfluence * WEIGHTS[0] + capsuleInfluence * WEIGHTS[1]
    totalScore += foodInfluence * WEIGHTS[2] + currentGameState.getScore() * WEIGHTS[3]
    return totalScore


# Abbreviation
better = betterEvaluationFunction
