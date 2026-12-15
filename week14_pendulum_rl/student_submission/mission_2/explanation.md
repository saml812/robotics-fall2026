# Mission 2 submission

- Name: Sam Lin
- Student ID/email: sam.lin45@login.cuny.edu
- Section: (not provided)
- Algorithm: DQN
- Observations: cart_position, cart_velocity, pole_angle, pole_angular_velocity
- Actions: -10, 10
- Reward function: 1 x alive each step + -5 x fell + 1 x cart position + 1 x cart velocity + 1 x pole angle + 1 x pole angular velocity
- Steps balanced: 300
- Mean cart offset: 5.5% of half-track

## Explanations

### Reward

Reward = 1 x alive - 5 x fell - 5 x |cart position| - 1 x |cart velocity| - 10 x |pole angle| - 1 x |pole angular velocity|.
- alive and fell: same as Mission 1, so the agent wants to survive.
- -5 x |cart position|: costs points the farther the cart is from the center, on either side. This is the main term for this mission.
- -1 x |cart velocity|: costs points for moving fast, so the cart doesn't race back and forth.
- -10 x |pole angle| and -1 x |pole angular velocity|: cost points for leaning and for spinning, so the agent keeps the pole still and upright.

Why these numbers: my first version used cos(pole angle), but it barely changes before the pole falls, and that run only lasted 58 steps. A version with -2 x |cart position| and no cart velocity term balanced 300 steps but averaged 13% of the half-track from center. Raising the cart penalty to -5 and adding the cart velocity term brought that down to 6%.

### Observation

All four: cart position, cart velocity, pole angle and pole angular velocity. To keep the cart centered, the agent has to see where the cart is (cart position) and whether it is moving away or coming back (cart velocity). Pole angle and pole spin are needed to balance.

In Mission 1, I removed the cart observations because a Q-table gets much bigger with each one. A DQN doesn't have that problem. It feeds the four numbers into a small neural network instead of looking up a row in a table, so adding an observation doesn't make it much harder to train.

### Action

Left push (-10) and right push (+10), the same as Mission 1. Mission 2 always trains for exactly 170 episodes, so I kept only two choices to make learning as easy as possible. In the tutorial, adding a 'no push' option barely helped (48 to 52 steps), and a five-force menu did worse (82). Even without a 'no push' option, the agent kept the cart within about 0.24 m of center by switching between small left and right pushes.

### Policy_Map

This is the same idea as the grid-game notebook, but a neural network computes it instead of looking it up in a table, so the map is smooth instead of blocky.

Preferred push: when the pole spins fast to the right, the agent pushes right, and when it spins fast to the left, it pushes left. That moves the cart under the falling pole. For slow spins the map has extra tilted stripes. I think these come from the agent also trying to keep the cart centered.

State value: the brightest area is a diagonal band through 'upright and still', and through states where the pole leans one way but is already rotating back. Those are easy to recover from. The darkest corners are where the pole leans one way and is still spinning further that way, so a fall is coming. The agent has learned which situations are safe and which are about to fail.