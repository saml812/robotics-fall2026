# Mission 3 submission

- Name: Sam Lin
- Student ID/email: sam.lin45@login.cuny.edu
- Section: (not provided)
- Algorithm: Q-learning
- Observations: animal_distance, cart_velocity, pole_angle, pole_angular_velocity
- Actions: -10, 0, 10
- Reward function: 1 x alive each step + 1 x pole angle + -5 x fell + 1 x distance to animal
- Steps balanced: 300
- Mean cart offset: 34.5% of half-track

## Explanations

### Reward

Reward = 1 x alive + 1 x cos(pole angle) - 5 x fell + 1 x |distance to animal|.
- The first three terms are my Mission 1 balancing reward: survive, keep the pole up, and don't fall.
- +1 x |distance to animal|: the farther the cart is from the animal, the more points it gets. This gives the agent a direct reason to stay away from the animal.

I did NOT reuse my Mission 2 reward. That reward gives points for keeping the cart at the center of the track, which is exactly where the animal is, so it would teach the agent to drive toward the animal.

Before training in the app, I tested some options with the same training code. Adding a big 'hit animal' penalty (-10 or -20) made the agent worse. With -10, it never reached 300 steps from any of 10 test starts (it fell after 46 to 172 steps). With -20, it hit the animal from 7 of 10 starts. The distance reward worked best. Its downside is that it also rewards going toward the edge of the track, so a cart that drifts too far could run off the end.

### Observation

Distance to animal, cart velocity, pole angle and pole angular velocity.
- Distance to animal: required for this mission. It tells the agent which side of the animal it is on (the start is random) and how close it is. Since the animal is at the center, this also tells the agent where the cart is on the track.
- Cart velocity: tells the agent if it is moving toward or away from the animal.
- Pole angle and pole spin: needed to balance, as in Mission 1.

In my tests, adding cart velocity made a big difference. Without it, the agent balanced from 13 of 20 random starts and hit the animal from 2. With it (and the 'no push' action), it balanced from 19 of 20 starts and never hit the animal.

### Action

Left push (-10), no push (0) and right push (+10). Here 'no push' matters. Near the animal, the safest thing is often to stay still instead of being forced to push every step. With only -10 and +10, the cart has to keep moving, which can carry it toward the animal. In the replay the cart stayed close to where it started, about 0.83 m from the animal on average (contact happens within about 0.38 m). In my tests, the version with 'no push' (and cart velocity) was the only one that never hit the animal.

### Policy_Map

The map shows the best push and how good each situation is, like reading a row of the grid-game notebook. But this map holds the cart at position 0, which is where the animal is. The agent never goes there, because touching the animal ends the episode. So these rows were barely trained: the map is almost all one color (push left), with one red strip (push right), and the values are mostly low. Only 163 of 12,288 table values were ever updated.

What the agent really learned is shown by the replay: it stays on its own side of the track, about 0.83 m from the animal, and keeps the pole up. It never learned 'avoid the animal' as an idea. It learned that, in the situations it visited, staying away and keeping the pole upright earned the most points.