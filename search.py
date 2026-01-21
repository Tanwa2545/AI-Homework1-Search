# search.py
# ---------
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


"""
In search.py, you will implement generic search algorithms which are called by
Pacman agents (in searchAgents.py).
"""

import util

class SearchProblem:
    """
    This class outlines the structure of a search problem, but doesn't implement
    any of the methods (in object-oriented terminology: an abstract class).

    You do not need to change anything in this class, ever.
    """

    def getStartState(self):
        """
        Returns the start state for the search problem.
        """
        util.raiseNotDefined()

    def isGoalState(self, state):
        """
          state: Search state

        Returns True if and only if the state is a valid goal state.
        """
        util.raiseNotDefined()

    def getSuccessors(self, state):
        """
          state: Search state

        For a given state, this should return a list of triples, (successor,
        action, stepCost), where 'successor' is a successor to the current
        state, 'action' is the action required to get there, and 'stepCost' is
        the incremental cost of expanding to that successor.
        """
        util.raiseNotDefined()

    def getCostOfActions(self, actions):
        """
         actions: A list of actions to take

        This method returns the total cost of a particular sequence of actions.
        The sequence must be composed of legal moves.
        """
        util.raiseNotDefined()


def tinyMazeSearch(problem):
    """
    Returns a sequence of moves that solves tinyMaze.  For any other maze, the
    sequence of moves will be incorrect, so only use this for tinyMaze.
    """
    from game import Directions
    s = Directions.SOUTH
    w = Directions.WEST
    return  [s, s, w, s, w, w, s, w]

def depthFirstSearch(problem: SearchProblem):
    """
    Search the deepest nodes in the search tree first.

    Your search algorithm needs to return a list of actions that reaches the
    goal. Make sure to implement a graph search algorithm.

    To get started, you might want to try some of these simple commands to
    understand the search problem that is being passed in:

    print("Start:", problem.getStartState())
    print("Is the start a goal?", problem.isGoalState(problem.getStartState()))
    print("Start's successors:", problem.getSuccessors(problem.getStartState()))
    """
    "*** YOUR CODE HERE ***"
    start_state = problem.getStartState()
    s = util.Stack()
    s.push((start_state, []))
    visited_node = set()
    while not s.isEmpty():
        current_state, path = s.pop()
        if problem.isGoalState(current_state):
            return path
        if current_state not in visited_node:
            visited_node.add(current_state)
            for successor_state, action, cost in problem.getSuccessors(current_state):
                new_path = path + [action]
                # print("add to stack: ", successor_state, " and path: ", new_path)
                s.push((successor_state, new_path))
    return []
    util.raiseNotDefined()

def breadthFirstSearch(problem: SearchProblem):
    """Search the shallowest nodes in the search tree first."""
    "*** YOUR CODE HERE ***"
    start_state = problem.getStartState()   
    q = util.Queue()
    q.push((start_state, []))
    visited_node = set()
    while not q.isEmpty():
        current_state, path = q.pop()
        if problem.isGoalState(current_state):
            # print("Final pathing:", path)
            return path
        if current_state not in visited_node:
            visited_node.add(current_state)
            for successor_state, action, cost in problem.getSuccessors(current_state):
                if successor_state not in visited_node:
                    new_path = path + [action]
                    # print("add to queue: ", successor_state, " and path: ", new_path)
                    q.push((successor_state, new_path))
    util.raiseNotDefined()

def uniformCostSearch(problem: SearchProblem):
    """Search the node of least total cost first."""
    "*** YOUR CODE HERE ***"
    start_state = problem.getStartState()   
    q = util.PriorityQueue()
    q.push((start_state, [], 0), 0)
    visited_node = set()
    while not q.isEmpty():
        current_state, path, current_cost = q.pop()
        if problem.isGoalState(current_state):
            # print("Final pathing: ", path)
            return path
        if current_state not in visited_node:
            visited_node.add(current_state)
            for successor_state, action, cost in problem.getSuccessors(current_state):
                if successor_state not in visited_node:
                    new_cost = current_cost + cost
                    new_path = path + [action]
                    # print("Current state: ", current_state ," move to: ", action," current cost: ", current_cost, " new cost: ", new_cost)
                    # print("add to queue: ", successor_state, " and path: ", new_path)
                    q.push((successor_state, new_path, new_cost), new_cost)
    util.raiseNotDefined()

def nullHeuristic(state, problem=None):
    """
    A heuristic function estimates the cost from the current state to the nearest
    goal in the provided SearchProblem.  This heuristic is trivial.
    """
    return 0

def aStarSearch(problem: SearchProblem, heuristic=nullHeuristic):
    """Search the node that has the lowest combined cost and heuristic first."""
    "*** YOUR CODE HERE ***"
    start_state = problem.getStartState()   
    q = util.PriorityQueue()
    cost_g = 0
    cost_h = heuristic(start_state, problem)
    cost_f = cost_g + cost_h
    q.push((start_state, [], cost_g), cost_f)
    visited_node = set()
    while not q.isEmpty():
        current_state, path, current_cost_g = q.pop()
        if problem.isGoalState(current_state):
            # print("Final pathing: ", path)
            return path
        if current_state not in visited_node:
            visited_node.add(current_state)
            for successor_state, action, cost in problem.getSuccessors(current_state):
                if successor_state not in visited_node:
                    new_cost_g = current_cost_g + cost
                    new_cost_h = heuristic(successor_state, problem)
                    new_cost_f = new_cost_g + new_cost_h
                    new_path = path + [action]
                    # print("Current state: ", current_state ," move to: ", action," current cost: ", current_cost, " new cost: ", new_cost)
                    # print("add to queue: ", successor_state, " and path: ", new_path)
                    q.push((successor_state, new_path, new_cost_g), new_cost_f)
    util.raiseNotDefined()


# Abbreviations
bfs = breadthFirstSearch
dfs = depthFirstSearch
astar = aStarSearch
ucs = uniformCostSearch
