# Final reflection

Respond to any or all of these prompts:

1. What did this activity make you think about regarding your own interests in robotics, computing, engineering, or related work?
2. How did this activity affect your motivation to do similar kinds of work in the future?
3. What value do you see in connecting technical or computing work with human, ethical, or societal considerations?
4. What stood out to you about the activity, and why?
5. Is there anything else you would like to share about your experience with the activity?

## Response

What stood out to me was how often my guesses were wrong. I thought giving the agent more information would always help, but with a Q-table, adding a fourth observation dropped the result from 180 steps to 48. Each extra observation makes the table much bigger, so the agent doesn't get enough practice in each situation. I also thought stronger pushes would always be better, but -20/+20 did much worse than -15/+15 because the cart overshot. I had to test things instead of assuming.

Mission 3 showed me why ethics matters in this kind of work. The agent could see the animal, but that didn't make it avoid the animal. It only cares about points. My Mission 2 reward gave points for staying in the middle of the track, which is exactly where the animal was, so reusing it would have taught the agent to drive toward the animal. I had to change the reward to give points for staying away from the animal, and add a 'no push' option so the cart could stay still. After that, the cart stayed on its own side, about 0.83 m from the animal, and never touched it. The lesson for me is that the computer doesn't know what we care about. If people or animals could be affected, the designer has to put that into the goal on purpose and then check what the system actually does.

_Word count: 235_
