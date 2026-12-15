# Mission 1 submission

- Name: Sam Lin
- Student ID/email: sam.lin45@login.cuny.edu
- Section: (not provided)
- Algorithm: Q-learning
- Observations: pole_angle, pole_angular_velocity
- Actions: -10, 10
- Reward function: 1 x alive each step + 1 x pole angle + -5 x fell
- Steps balanced: 300
- Mean cart offset: 4.2% of half-track

## Explanations

### Reward

Reward = 1 x alive + 1 x cos(pole angle) - 5 x fell.
- +1 alive: the agent earns a point for every step it survives. The tutorial showed that without this, the agent learns to end the episode early.
- cos(pole angle): gives up to 1 extra point when the pole is straight up, and the same for a lean either way.
- -5 x fell: falling costs 5 points, so the agent learns which situations lead to a fall.
I kept it simple because Mission 1 only asks the agent to balance. I did not add anything about the cart's position, so nothing competes with balancing. One thing I learned: cos(pole angle) hardly changes before the pole counts as fallen (only 12 degrees), so most of the learning comes from the alive and fell terms.

### Observation

Pole angle and pole angular velocity (spin) only. These two say which way the pole leans and which way it is falling, which is all you need to decide which way to push.

I left out the cart observations because each extra observation makes the Q-table much bigger and slower to fill in. In an earlier attempt, cart velocity + pole angle + pole spin balanced only 49 steps, and only 65 of its 1,024 table values were ever updated.

I also changed two settings. I set Q-table buckets from 8 to 12 so pole spin is split into finer steps. I lowered learning speed from 0.2 to 0.1 so each update changes the table more gently. I tested these offline first: with 8 buckets and speed 0.2, the last 100 training episodes averaged about 185 steps. With 12 buckets and speed 0.1, all of the last 100 episodes reached 300.

### Action

Left push (-10) and right push (+10). With only two actions, each row of the Q-table has only two values to learn. In the tutorial, adding a 'no push' option only went from 48 to 52 steps, and a menu of five forces did worse (82 steps), so I kept it at two. Pushes of 10 are strong enough to catch the pole if the agent reacts early. The downside is that the agent can never stop pushing, so the cart keeps making small back-and-forth moves instead of standing still.

### Policy_Map

Each rectangle on the map is one row of the Q-table, like one line in the grid-game notebook. Its color shows which push has the higher score in that row.

Preferred push: when the pole leans right with small or medium spin, the agent pushes right. When it leans left, it mostly pushes left. So the agent learned 'push the cart toward the side the pole is falling', which gets the cart back under the pole.

State value: the bright band in the middle means 'this situation is good, I can keep balancing from here'. That is when the pole is spinning slowly. The dark areas at the top and bottom are where the pole spins fast, so a fall is likely.

Only 25 of the 288 table values were updated, so the agent only learned the situations it actually visits near upright. That was enough to balance every time.