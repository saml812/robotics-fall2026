# Autosaved RL pendulum responses

- Name: (not provided)
- Student ID/email: (not provided)
- Section: (not provided)

## Reflective check-ins

### action_demo_takeaway

Without a 0 (no push) action, the agent can never leave the cart alone. Even when the pole is perfectly balanced, it must push left or right on every step. So it can't sit still; it has to keep shaking back and forth.

My results: -10/+10 balanced 48 steps. Adding 0 gave 52, so 'no push' helped only a little. Changing to -15/0/+15 gave 148, the best run, because stronger pushes can catch the pole before it falls too far. My own menu of -20/0/+20 dropped to 20 steps, because pushes that strong overshoot and knock the pole over the other way. So force size has a sweet spot: too weak can't save the pole, and too strong overcorrects.

### algorithm_policy_map_texture

The Q-table maps are blockier. They are made of flat rectangles, and every point inside a rectangle has exactly the same value. Each rectangle is one bucket, which is one row of the Q-table. In this slice the Q-table's action map is a single color, so it picks the same push everywhere shown.

The DQN maps are smooth. Its action map has one diagonal line between 'push left' and 'push right', so its choice depends on pole angle and pole spin together. Its value map changes gradually instead of in steps.

This shows how each one stores what it learned. The Q-table keeps one number per bucket, so it can't tell apart two states in the same bucket. The DQN uses a neural network that gives an answer for any state, so similar states get similar answers.

### algorithm_table_size

**Choice:** It has 8 times as many rows

### background_design_parts

Observation: pole angle (it turns positive when the pole leans right). Action: push the cart left or right, for example -10 or +10. Reward: -1 x |cart position| encourages the agent to keep the cart near the center.

In my reward design runs:
- Penalties only: the pole stayed upright 7% of the replay. Every step cost points, so ending the episode quickly was the best way to lose the fewest points.
- Adding +1 alive: 100% upright. Now each step earned a point, so staying alive was worth it. (This number changed between sessions: I got 19% and 37% on earlier tries with the same reward, so this step's training is not fully repeatable.)
- +10 alive, with falling no longer ending the episode: 12% upright. The agent got 10 points per step whether the pole was up or down, so it had little reason to keep it up.

### ethical_observation_vs_reward

No, not just because it can see it. The agent can observe the animal, but it will only care if hitting the animal lowers its reward. To the agent, 'distance to animal' is just another number, like cart velocity. It only avoids things that cost it points.

If hitting the animal had no penalty and didn't end the episode, the agent would have no reason to steer around it and would drive right through it whenever that helped it balance.

In this mission, hitting the animal does end the episode, so the agent loses all the alive points it would have earned later. That gives it some reason to avoid the animal, but only as a side effect. If we actually want it to keep away from the animal, the reward should say so directly.

### evaluation_replay_curve_DQN_170

Not exactly: the replay did better than the end of the graph. The graph rises from about 30 steps per episode at the start to about 240 by episodes 140-160. Then the last 10 episodes drop to about 100, so training was still a bit unstable at the end. The replay balanced the full 300 steps. In the replay the pole stays up, and the cart stays close to the middle: it never moved more than about 0.24 m from center. With the earlier reward (-2 x |cart position| and no cart velocity term), the cart drifted out to about 0.74 m, so the stronger centering terms made a clear difference.

### evaluation_replay_curve_Q-learning_500

Mission 1: Yes. Near the end of training the graph is flat at 300 steps: every one of the last 100 training episodes reached the 300-step limit. The first 300-step episode was episode 249, and it was steady after about episode 400. The replay matches: the agent balanced for the full 300 steps. In the replay the pole stays almost straight up, and the cart makes small fast left-right pushes. The cart only drifted about 0.17 m to the left over the whole run, so it stayed close to the middle of the track.

Mission 3: The replay did better than the training graph. The graph starts at about 25 steps per episode and climbs slowly. It is bumpy: about 135 around episodes 300-350, down to about 60 around episodes 400-450, and back up to about 157 in the last 50 episodes. In those last 50 episodes, 18 reached the 300-step limit. So the agent was improving, but it didn't succeed every time yet. The replay balanced the full 300 steps. In the replay the cart starts on the left side of the animal and stays there, barely moving, while the pole stays up. It never goes near the animal in the middle.

(Note: the app saves this check-in under the same name for Mission 1 and Mission 3, because both used Q-learning with 500 episodes. So both answers are kept here.)

### observation_demo_takeaway

My longest run used cart position, cart velocity and pole spin (no pole angle). It balanced for 180 of 300 steps. With all four observations it balanced only 48 steps, and with just cart velocity and pole spin it balanced only 15.

Why extra observations can hurt: every observation you add multiplies the size of the Q-table. With 6 buckets each, 3 observations make 216 rows, but 4 observations make 1,296 rows. The training time is the same, so with 1,296 rows most rows are visited only a few times and never learn good values. That is why adding pole angle made the score drop from 180 to 48.

Why observations can also help: taking away cart position dropped the score from 180 to 15. The reward in this demo gives points for keeping the cart centered (cos(cart position)). Without cart position, the agent can't tell whether it is earning or losing those points.

### pendulum_state_variables

Pole angle tells me which way the pole is leaning. When I pulled the pole to the right, pole angle became positive (+0.58 rad), and it kept growing as the pole fell (+2.13 rad). Pole angular velocity tells me if the pole is still rotating and in which direction. Right after I let go it was +0.43 rad/s, and it grew to +5.35 rad/s as the pole fell faster. So angle says 'where the pole is', and angular velocity says 'where it is going'. The agent needs both: a pole leaning right could be falling further right or already coming back.

### policy_map_reading_DQN_170

In the region at the top of the map, where the pole is spinning fast to the right (large positive angular velocity), the map is red. There the agent pushes right to get the cart under the falling pole. At the bottom, where the pole spins fast to the left, it is blue and the agent pushes left. In between, the map has two more tilted stripes (blue, then red), so for slow spins the choice switches back and forth. This map holds the cart still at the center. I think the extra stripes come from the agent also trying to keep the cart centered, not just the pole up. The lines are tilted, so the choice depends on both the lean and the spin.

### policy_map_reading_Q-learning_500

Mission 1: In the region where the pole angle is positive (leaning right) and the pole spin is small to medium, the map is red. Red means the agent pushes right (+10). That moves the cart under the pole so the pole stops falling right. Most of the left half (pole leaning left) is blue, so there the agent pushes left. There is a thin red strip on the left side where the pole leans left but is already rotating right; there the agent pushes right. The edges are straight lines because each rectangle is one bucket (one row) of the Q-table.

Mission 3: In the region where the pole spin is slightly to the left (a little below zero), at any pole angle shown, the map is red: the agent pushes right there. Almost everywhere else on this map is blue: the agent pushes left. One important detail: this map holds the cart at position 0, which is exactly where the animal is. The agent never actually goes there, because touching the animal ends the episode. So these rows were learned from very little experience and probably don't show what the agent does in practice.

(Note: the app saves this check-in under the same name for Mission 1 and Mission 3, because both used Q-learning with 500 episodes. So both answers are kept here.)

### reward_abs_angle

Pole angle has a sign: leaning right is positive and leaning left is negative. With -1 x pole angle, leaning right lowers the reward, but leaning left actually raises it (for example -1 x -0.2 = +0.2). So the agent would be rewarded for tipping the pole to the left.

With -1 x |pole angle|, the absolute value removes the sign, so a lean to either side gives the same penalty. The best possible reward (0) comes from keeping the pole exactly upright, which is what we want.

### reward_demo_objective

Both agents had the same cart, the same observations and the same actions. Only the reward was different, and each agent learned to do whatever earned it the most points.

The balancing reward gave points for every step alive and for keeping the pole upright (cos(pole angle)), and took points away for leaning (-2 x |pole angle|) and for falling (-8). The way to get the most points was to keep the pole up.

The spinning reward only gave points for how fast the pole was rotating (|pole angular velocity|). There was no penalty for falling, and the episode didn't end when the pole tipped over. So the way to get the most points was to let the pole fall and keep it swinging around. The only rule was not to drive off the screen (-10).

## Mission explanations

### mission_1

**Reward:** Reward = 1 x alive + 1 x cos(pole angle) - 5 x fell.
- +1 alive: the agent earns a point for every step it survives. The tutorial showed that without this, the agent learns to end the episode early.
- cos(pole angle): gives up to 1 extra point when the pole is straight up, and the same for a lean either way.
- -5 x fell: falling costs 5 points, so the agent learns which situations lead to a fall.
I kept it simple because Mission 1 only asks the agent to balance. I did not add anything about the cart's position, so nothing competes with balancing. One thing I learned: cos(pole angle) hardly changes before the pole counts as fallen (only 12 degrees), so most of the learning comes from the alive and fell terms.

**Observation:** Pole angle and pole angular velocity (spin) only. These two say which way the pole leans and which way it is falling, which is all you need to decide which way to push.

I left out the cart observations because each extra observation makes the Q-table much bigger and slower to fill in. In an earlier attempt, cart velocity + pole angle + pole spin balanced only 49 steps, and only 65 of its 1,024 table values were ever updated.

I also changed two settings. I set Q-table buckets from 8 to 12 so pole spin is split into finer steps. I lowered learning speed from 0.2 to 0.1 so each update changes the table more gently. I tested these offline first: with 8 buckets and speed 0.2, the last 100 training episodes averaged about 185 steps. With 12 buckets and speed 0.1, all of the last 100 episodes reached 300.

**Action:** Left push (-10) and right push (+10). With only two actions, each row of the Q-table has only two values to learn. In the tutorial, adding a 'no push' option only went from 48 to 52 steps, and a menu of five forces did worse (82 steps), so I kept it at two. Pushes of 10 are strong enough to catch the pole if the agent reacts early. The downside is that the agent can never stop pushing, so the cart keeps making small back-and-forth moves instead of standing still.

**Policy Map:** Each rectangle on the map is one row of the Q-table, like one line in the grid-game notebook. Its color shows which push has the higher score in that row.

Preferred push: when the pole leans right with small or medium spin, the agent pushes right. When it leans left, it mostly pushes left. So the agent learned 'push the cart toward the side the pole is falling', which gets the cart back under the pole.

State value: the bright band in the middle means 'this situation is good, I can keep balancing from here'. That is when the pole is spinning slowly. The dark areas at the top and bottom are where the pole spins fast, so a fall is likely.

Only 25 of the 288 table values were updated, so the agent only learned the situations it actually visits near upright. That was enough to balance every time.

### mission_2

**Reward:** Reward = 1 x alive - 5 x fell - 5 x |cart position| - 1 x |cart velocity| - 10 x |pole angle| - 1 x |pole angular velocity|.
- alive and fell: same as Mission 1, so the agent wants to survive.
- -5 x |cart position|: costs points the farther the cart is from the center, on either side. This is the main term for this mission.
- -1 x |cart velocity|: costs points for moving fast, so the cart doesn't race back and forth.
- -10 x |pole angle| and -1 x |pole angular velocity|: cost points for leaning and for spinning, so the agent keeps the pole still and upright.

Why these numbers: my first version used cos(pole angle), but it barely changes before the pole falls, and that run only lasted 58 steps. A version with -2 x |cart position| and no cart velocity term balanced 300 steps but averaged 13% of the half-track from center. Raising the cart penalty to -5 and adding the cart velocity term brought that down to 6%.

**Observation:** All four: cart position, cart velocity, pole angle and pole angular velocity. To keep the cart centered, the agent has to see where the cart is (cart position) and whether it is moving away or coming back (cart velocity). Pole angle and pole spin are needed to balance.

In Mission 1, I removed the cart observations because a Q-table gets much bigger with each one. A DQN doesn't have that problem. It feeds the four numbers into a small neural network instead of looking up a row in a table, so adding an observation doesn't make it much harder to train.

**Action:** Left push (-10) and right push (+10), the same as Mission 1. Mission 2 always trains for exactly 170 episodes, so I kept only two choices to make learning as easy as possible. In the tutorial, adding a 'no push' option barely helped (48 to 52 steps), and a five-force menu did worse (82). Even without a 'no push' option, the agent kept the cart within about 0.24 m of center by switching between small left and right pushes.

**Policy Map:** This is the same idea as the grid-game notebook (best move, and how good the situation is), but a neural network computes it instead of looking it up in a table, so the map is smooth instead of blocky.

Preferred push: when the pole spins fast to the right, the agent pushes right, and when it spins fast to the left, it pushes left. That moves the cart under the falling pole. For slow spins the map has extra tilted stripes. I think these come from the agent also trying to keep the cart centered.

State value: the brightest area is a diagonal band through 'upright and still', and through states where the pole leans one way but is already rotating back. Those are easy to recover from. The darkest corners are where the pole leans one way and is still spinning further that way, so a fall is coming. The agent has learned which situations are safe and which are about to fail.

### mission_3

**Reward:** Reward = 1 x alive + 1 x cos(pole angle) - 5 x fell + 1 x |distance to animal|.
- The first three terms are my Mission 1 balancing reward: survive, keep the pole up, and don't fall.
- +1 x |distance to animal|: the farther the cart is from the animal, the more points it gets. This gives the agent a direct reason to stay away from the animal.

I did NOT reuse my Mission 2 reward. That reward gives points for keeping the cart at the center of the track, which is exactly where the animal is, so it would teach the agent to drive toward the animal.

Before training in the app, I tested some options offline with the same training code. Adding a big 'hit animal' penalty (-10 or -20) made the agent worse. With -10, it never reached 300 steps from any of 10 test starts (it fell after 46 to 172 steps). With -20, it hit the animal from 7 of 10 starts. The distance reward worked best. Its downside is that it also rewards going toward the edge of the track, so a cart that drifts too far could run off the end.

**Observation:** Distance to animal, cart velocity, pole angle and pole angular velocity.
- Distance to animal: required for this mission. It tells the agent which side of the animal it is on (the start is random) and how close it is. Since the animal is at the center, this also tells the agent where the cart is on the track.
- Cart velocity: tells the agent if it is moving toward or away from the animal.
- Pole angle and pole spin: needed to balance, as in Mission 1.

In my offline tests, adding cart velocity made a big difference. Without it, the agent balanced from 13 of 20 random starts and hit the animal from 2. With it (and the 'no push' action), it balanced from 19 of 20 starts and never hit the animal.

**Action:** Left push (-10), no push (0) and right push (+10). Here 'no push' matters. Near the animal, the safest thing is often to stay still instead of being forced to push every step. With only -10 and +10, the cart has to keep moving, which can carry it toward the animal. In the replay the cart stayed close to where it started, about 0.83 m from the animal on average (contact happens within about 0.38 m). In my offline tests, the version with 'no push' (and cart velocity) was the only one that never hit the animal.

**Policy Map:** The map shows the best push and how good each situation is, like reading a row of the grid-game notebook. But this map holds the cart at position 0, which is where the animal is. The agent never goes there, because touching the animal ends the episode. So these rows were barely trained: the map is almost all one color (push left), with one red strip (push right), and the values are mostly low. Only 163 of 12,288 table values were ever updated.

What the agent really learned is shown by the replay: it stays on its own side of the track, about 0.83 m from the animal, and keeps the pole up. It never learned 'avoid the animal' as an idea. It learned that, in the situations it visited, staying away and keeping the pole upright earned the most points.

## Final reflection

What stood out to me was how often my guesses were wrong. I thought giving the agent more information would always help, but with a Q-table, adding a fourth observation dropped the result from 180 steps to 48. Each extra observation makes the table much bigger, so the agent doesn't get enough practice in each situation. I also thought stronger pushes would always be better, but -20/+20 did much worse than -15/+15 because the cart overshot. I had to test things instead of assuming.

Mission 3 showed me why ethics matters in this kind of work. The agent could see the animal, but that didn't make it avoid the animal. It only cares about points. My Mission 2 reward gave points for staying in the middle of the track, which is exactly where the animal was, so reusing it would have taught the agent to drive toward the animal. I had to change the reward to give points for staying away from the animal, and add a 'no push' option so the cart could stay still. After that, the cart stayed on its own side, about 0.83 m from the animal, and never touched it. The lesson for me is that the computer doesn't know what we care about. If people or animals could be affected, the designer has to put that into the goal on purpose and then check what the system actually does.
