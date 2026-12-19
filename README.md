# Road Networks — fastest Python shortest paths

Multi-source Dijkstra over up to 32 weighted directed maps, written for
least CPU time in pure Python (standard library only).

Approach: C-scanner bulk integer parse, interleaved adjacency lists,
packed-integer heap entries, Dial bucket queues when the largest road
length is small, a reachability walk for all-zero maps, and a dense
matrix dedupe for tiny maps buried in parallel roads.

[![make.fun · u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/hioraeriska/road-networks-v9/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/hioraeriska/road-networks-v9/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

Competition: https://make.fun/c/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5
