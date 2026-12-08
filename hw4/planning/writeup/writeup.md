# Project 4: Planning 

Replace this with your own writeup! Please place all figures and answer all questions in this directory.

**Q0** Assembled battery mount:

<img src="battery_mount.jpg" alt="Image of battery mount" width="300"/>

**Q1.2** A* Shortest Path Figure: 

![](astar.png)

**Q2.1** RRT Path Figure:

![](rrt.png)

**Q3**

A* beats RRT Figure:
![](astar_beats_rrt.png)

A* is better than RRT because It follows a fairly direct search because it is guided by its heuristic and limits the options of expansion. RRT samples a random node in the map and so it is very likely due to obstacle density that expansion collides with a wall; A* doesn't have the same problem. A* will also prioritize expansions closer to the goal which is good for vertical passages in the direction of goal as the nodes along the passage will be explored in sequence.

RRT beats A* Figure:
![](rrt_beats_astar.png)

RRT is better than A* because A*'s search will be directed toward the goal because of the heuristic, meaning it will expand many nodes that are not on the correct path to the goal (i.e. to the right). This is because the nodes with the lowest f-value will be the ones physically closer to the goal due to the Euclidean distance heuristic. RRT will also expand many nodes but it will not be biased to the incorrect direction (towards the goal) and will expand toward the tunnel much quicker than A*. It still may explore nodes in the goal direction but due to open area (Voronoi region) bias it should be better. 


**Q4**

Q4.2
![](cant_path_astar_foxglove.png)

A* cound not find a path for the start and goal. The goal pose is in a tight pocket against the wall, facing into it.The roadmap use Dubins curves, so teh car can not turn into that pocket and end up facing the wall without hittting it. That makes every curve into the goal either collides or is linger that 1.5 m  coonection limit. 

Q4.3

![](multiple_plots_foxglove.png)

With the same start and gola, A* in pink follows the precompute4 Dubin roadmap and gives a smooth path that respect the car turning radius at a cost of 86.2. RRT in green rows a random tree and return a pahtthat is 47% longer at cost 126.7. So it did no minimize the cost and stop at the first path it find. 

## AI usage (-8 pts if incomplete)
**Did you use AI for this assignment? If so, how was it used? Either state "no AI was used" or explain *how* it was used. Failure to complete this section will result in 10% of your grade being lost**

no AI was used

## Feedback

**How much time did you spend on this assignment?**

4h on coding and debugging, 2h+ on testing, Q0, and other parts

**Do you have any feedback for this assignment?**

Part 1.1 could have done with better tests, specifically testing mismatched size q1 and q2. A* and RRT implentation tasks were good for learning. Part 4.1 was a little confusing on what we needed to do. In terms of timing, we would have liked if this project was a few days earlier so that there would be more time for HW5 instead of it being due so soon and so close to the final project.
