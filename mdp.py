import random
import matplotlib.pyplot as plt
import numpy as np

class FinancesMDP:
    def __init__(self, seed=None, max_steps=90, gamma=0.90):
        self.rng = random.Random(seed)
        self.max_steps = max_steps
        self.gamma = gamma
        self.state = None
        self.time = 0

        self.states = ["Rich", "Some", "Broke", "Addicted"]

        # a(s)
        self.actions = {
            "Rich":     ["Invest", "Spend", "Work", "Drugs"],
            "Some":     ["Invest", "Spend", "Work", "Drugs"],
            "Broke":    ["Work", "Drugs"],
            "Addicted": ["Drugs", "Recover"],
        }

        # p(s' | s, a)
        self.transitions = {
            ("Rich", "Invest"):      {"Rich": 0.7, "Some": 0.2, "Broke": 0.1, "Addicted": 0.0},
            ("Rich", "Spend"):       {"Rich": 0.3, "Some": 0.6, "Broke": 0.1, "Addicted": 0.0},
            ("Rich", "Work"):        {"Rich": 1.0, "Some": 0.0, "Broke": 0.0, "Addicted": 0.0},
            ("Rich", "Drugs"):       {"Rich": 0.1, "Some": 0.0, "Broke": 0.0, "Addicted": 0.9},
            ("Some", "Invest"):      {"Rich": 0.3, "Some": 0.3, "Broke": 0.4, "Addicted": 0.0},
            ("Some", "Spend"):       {"Rich": 0.0, "Some": 0.5, "Broke": 0.5, "Addicted": 0.0},
            ("Some", "Work"):        {"Rich": 0.1, "Some": 0.9, "Broke": 0.0, "Addicted": 0.0},
            ("Some", "Drugs"):       {"Rich": 0.0, "Some": 0.1, "Broke": 0.0, "Addicted": 0.9},
            ("Broke", "Work"):       {"Rich": 0.0, "Some": 0.5, "Broke": 0.5, "Addicted": 0.0},
            ("Broke", "Drugs"):      {"Rich": 0.0, "Some": 0.0, "Broke": 0.1, "Addicted": 0.9},
            ("Addicted", "Drugs"):   {"Rich": 0.0, "Some": 0.0, "Broke": 0.0, "Addicted": 1.0},
            ("Addicted", "Recover"): {"Rich": 0.0, "Some": 0.0, "Broke": 0.5, "Addicted": 0.5},
        }

        # r(s, a)
        self.rewards = {
            ("Rich", "Invest"): 5,   ("Rich", "Spend"): 9,  ("Rich", "Work"): -2,  ("Rich", "Drugs"): 35,
            ("Some", "Invest"): 3,   ("Some", "Spend"): 8,  ("Some", "Work"): -2,  ("Some", "Drugs"): 35,
            ("Broke", "Work"): -1,   ("Broke", "Drugs"): 35,
            ("Addicted", "Drugs"): -10, ("Addicted", "Recover"): -30,
        }

        # bonus(s')
        self.bonus = {"Rich": 5, "Some": 0, "Broke": -8, "Addicted": 0}

    def reset(self):
        self.state = self.rng.choices(self.states, weights=[0.1, 0.6, 0.3, 0])[0]
        self.time = 0
        return self.state

    def step(self, action):
        transitions = self.transitions[(self.state, action)]
        new_state = self.rng.choices(list(transitions.keys()), weights=transitions.values(), k = 1)[0]
        reward = self.rewards[(self.state, action)] + self.bonus[new_state]
        self.state = new_state
        self.time += 1

        return self.state, reward, self.time == self.max_steps

    def q_value(self, s, a, V):
        return sum(p * (self.rewards[(s, a)] + self.bonus[s2] + self.gamma * V[s2]) 
                    for s2, p in self.transitions[(s, a)].items())

    def value_iteration(self, theta=1e-4):
        V = {s: 0 for s in self.states}
        policy = {s: "" for s in self.states}
        delta_history = []
        converged = False

        while not converged:
            V_new = V.copy()
            changes = []

            for state in V:
                q_values = []
                for action in self.actions[state]:
                    q_values.append((self.q_value(state, action, V), action))

                best_q, best_action = max(q_values)
                V_new[state] = best_q
                policy[state] = best_action

                changes.append(abs(V_new[state] - V[state]))

            delta = max(changes)
            converged = delta < theta             

            delta_history.append(delta)
            V = V_new

        return V, policy, len(delta_history)

    def q_table(self):
        V = self.value_iteration()[0]

        q_table = {}

        for s in self.states:
            for a in self.actions[s]:
                q_table[(s, a)] = self.q_value(s, a, V)

        return q_table

    def policy_evaluation(self, policy, theta=1e-4):        
        V = {s: 0 for s in self.states}
        delta_history = []
        converged = False

        while not converged:
            V_new = V.copy()
            changes = []

            for state in V:
                q = self.q_value(state, policy[state], V)

                V_new[state] = q

                changes.append(abs(V_new[state] - V[state]))

            delta = max(changes)
            converged = delta < theta             

            delta_history.append(delta)
            V = V_new

        return V, len(delta_history)








    

    