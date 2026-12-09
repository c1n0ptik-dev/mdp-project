# Sprint 2: Solving my MDP with the model

## The model

My MDP is about personal finance during a person's life, where every step is one year. A person can be Rich, have Some money, be Broke, or be Addicted. Every year they choose what to do: Invest, Spend, Work, take Drugs, or, if they are addicted, try to Recover. I came up with the probabilities myself, based on how I think money works in real life: rich people are more stable, people with some money can quickly drop to Broke, and working slowly helps broke people get back up.

The reward for a year is the reward of the action plus a small bonus for where you end up (+5 for Rich, 0 for Some, −8 for Broke, 0 for Addicted).

After the feedback I added a trap. Taking drugs gives +35 the first time, but in 90% of the cases you end up Addicted. Once you are addicted, drugs only give −10 per year, and the only way out is Recover, which costs −30 and only works half of the time. So for someone who only thinks about now, drugs look like a great deal, but in the long run they are a disaster.

For this analysis I treat the model as if it never ends, and I use γ = 0.99, so the agent cares a lot about the future.

## Results (gamma = 0.99, theta = 0.0001)

### Value iteration

| State    | V*     | Best action |
|----------|--------|-------------|
| Rich     | 299.99 | Work        |
| Some     | 274.67 | Invest      |
| Broke    | 259.33 | Work        |
| Addicted | 186.86 | Recover     |

It took 1012 sweeps to converge.

### Policy evaluation

I evaluated two policies: the optimal one from value iteration, and a "live for the moment" policy (Spend when Rich or Some, Drugs when Broke or Addicted).

| State    | Optimal policy | Live for the moment |
|----------|----------------|---------------------|
| Rich     | 299.99         | −901.01             |
| Some     | 274.67         | −924.18             |
| Broke    | 259.33         | −950.93             |
| Addicted | 186.86         | −999.99             |
| Sweeps   | 1027           | 1147                |

### Q-table (computed with V*)

| State \ Action | Invest     | Spend  | Work       | Drugs  | Recover    |
|----------------|------------|--------|------------|--------|------------|
| Rich           | 295.65     | 287.62 | **299.99** | 231.69 | –          |
| Some           | **274.67** | 268.33 | 272.93     | 228.69 | –          |
| Broke          | –          | –      | **259.33** | 226.37 | –          |
| Addicted       | –          | –      | –          | 174.99 | **186.86** |

The bold number in each row is the highest Q, so that is the best action in that state.

## Policy comparison

Value iteration found this policy: work when you are rich, invest when you have some money, work when you are broke, and try to recover when you are addicted.

To check my code, I ran policy evaluation on this same policy. It gave the same values as value iteration (the difference is smaller than 0.0001), so both functions agree with each other. The Q-table agrees too: in every state the highest Q is exactly V*, and it belongs to the same action.

The "live for the moment" policy does really badly, with values around −900 to −1000. V(Addicted) is −1000, which is exactly −10 / (1 − 0.99): you stay addicted forever and lose 10 every year. Compared with the optimal policy, living for the moment costs around 1200 points in every state, and almost all of that comes from the drug trap.
