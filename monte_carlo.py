from mdp import FinancesMDP

GAMMA = 0.9
MAX_STEPS = 90
SEEDS = [10, 20, 30, 43, 55]
N_EPISODES = 10000
EPSILON = 0.1

def monte_carlo(policy, n_episodes):
    all_V = []                                

    for seed in SEEDS:
        mdp = FinancesMDP(seed, MAX_STEPS, GAMMA)
        episodes = []

        for _ in range(n_episodes):
            state = mdp.reset()
            finished = False
            episode = []

            while not finished:
                action = policy[state]
                next_state, reward, finished = mdp.step(action)
                episode.append((state, reward))  
                state = next_state

            episodes.append(episode)

        V = {s: 0.0 for s in mdp.states}
        N = {s: 0 for s in mdp.states}

        for episode in episodes:
            G = 0
            for state, reward in reversed(episode):
                G = reward + GAMMA * G
                N[state] += 1
                V[state] += (1 / N[state]) * (G - V[state])

        all_V.append((V, N))


    states = all_V[0][0].keys()
    V_mean = {}
    for s in states:
        values = [V[s] for V, N in all_V if N[s] > 0]
        V_mean[s] = sum(values) / len(values) if values else None   
    return V_mean, all_V


def e_greedy(optimal_policy, n_episodes):
    results = []

    for seed in SEEDS:
        mdp = FinancesMDP(seed, MAX_STEPS, GAMMA)
        pairs = [(state, action) for state in mdp.states for action in mdp.actions[state]]
        Q = {pair: 0.0 for pair in pairs}
        N = {pair: 0 for pair in pairs}

        for _ in range(n_episodes):
            state = mdp.reset()
            finished = False
            episode = []

            while not finished:
                if mdp.rng.random() < EPSILON:
                    action = mdp.rng.choice(mdp.actions[state])
                else:
                    action = max(mdp.actions[state], key=lambda a: Q[(state, a)])

                next_state, reward, finished = mdp.step(action)
                episode.append((state, action, reward))
                state = next_state  

            G = 0
            for state, action, reward in reversed(episode):
                pair = (state, action)
                G = reward + GAMMA * G
                N[pair] += 1
                Q[pair] += (1 / N[pair]) * (G - Q[pair])

        learned_policy = {s: max(mdp.actions[s], key=lambda a: Q[(s, a)]) for s in mdp.states}
        results.append((seed, learned_policy, Q))

    counter = 0
    for res in results:
        if res[1] == optimal_policy:
            counter += 1

    Q_avg = {}

    for pair in results[0][2]:            
        total = 0
        for seed, _, Q in results:       
            total += Q[pair]
        Q_avg[pair] = total / len(results)   

    return results, Q_avg, counter


model = FinancesMDP(SEEDS[0], MAX_STEPS, GAMMA)
V_star, optimal_policy, sweeps = model.value_iteration()   
V_mc, runs = monte_carlo(optimal_policy, N_EPISODES)
print("Model V:", V_star)
print("MC V:", V_mc)


res, Q_avg, counter = e_greedy(optimal_policy, N_EPISODES)
print("Model V:", res)
print("MC V:", Q_avg)
    
