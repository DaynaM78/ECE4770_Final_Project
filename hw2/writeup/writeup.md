<!---
If you're new to markdown, check out this reference: https://www.markdownguide.org/basic-syntax/
-->

# Writeup

## Q0. Investigating Transforms in Foxglove (10 pts)

**Q0.1:**
base_link: the rover moves forward along the positive x-axis, represented by the red axis in Foxglove.

When the rover move forward, both the left and right wheels move in the positive direction according to their coordinate frames and the right-hand rule. Both wheels are rotating counterclockwise.

## Q1. Identifying a Kinematic Model (20 pts)

**Q1.1:** 
<img width="487" height="248" alt="image" src="./Q1.1.png" />

<!---
You can use LaTeX syntax like so: $a_{example} = b_{example} + c_{example}$.
You can use $\upsilon$ for linear velocity and $\omega$ for angular velocity.

If you prefer to write out your work, you can include it in an image as follows:
![image description](./image_path.png)
-->

**Q1.2:**
<img width="260" height="70" alt="image" src="./Q1.2.png" />

**Q1.3:** 
<img width="511" height="169" alt="image" src="./Q1.3.png" />



## Q2. Inverse Kinematics (20 pts)

**Q2.2:** 
The plot below compares the predicted angular velocities from  inverse kinematics with the actual wheel velocities.
![Predicted Angular Velocities/ Actual Wheel velocity](./Q2.1_plot.png)


**Q2.3:** 
The predicted and actual angular velocities are close and follow each other for both wheels. So the inverse kinematics model closely approximates the rover's wheel motion.

In the plot, initially the wheels rotate backward with velocities approximately -13 to -15rad/s. When the rover changes direction, both velocities increase to approximately 16 to 18 rad/s. And during steady forward motion, the predicted and measured velocities nearly overlap.

The largest discrepancies occur during changes in velocity, like transitioning between backward and forward motion. These differences may be caused by motor response delay or just friction. 

But we can conclude that the plot shows that our inverse kinematics model accurately captures the expected wheel velocity. 


## Q3. Forward Kinematics (20 pts)

**Q3.2:** 
For the linear velocity, the commanded and actual velocities looked fairly similar. There was a bit of variation but not significant since both graphs look relatively linear. For angular velocity, there was a lot of difference between the commanded and actual velocities. The actual velocity showed a lot of variation (line was fluctuating) while the commanded was a rising straight line. These differences can be attributed to the friction and uneven surface of the floor, which can cause the rotation to be rough. Since the ground is not frictionless and fully even, the wheels experience different resistance as they travel, causing fluctuations in angular velocity while turning.

![Forward Kinematics](./plot_Q3.1.png)

## Q4. Calculating an Odometry Solution (30 pts)

**Q4.3:**   

1. The rover is shown to move forward (+x) when the joystick is moved forward, but it isn't actually moving horizontally as it is suspended in the air. The wheels are spinning correctly but the odometry cannot detect that the rover is not actually moving.
2. Upon forward movement, the rover is shown to turn toward the side of the stopped wheel which is correct. The odometry interprets one stopped wheel and one moving wheel as a turn.
3. The rover is shown to move forward uninterrupted when in reality it is bumping up against the wall. The odometry is correctly recording the wheels as rolling but it cannot recognize that the rover is stopped.

In both 1) and 3) it would be useful to use the LIDAR to localize the robot based on other landmarks like desks or room layout. The LIDAR information could supplement the odometry information to identify the robot's position and see that it was not moving. For 1) the odometry could also be improved by adding wheel friction sensors: upon seeing zero friction it should be able to deduce that the rover was not on the ground.

## Feedback

**How much time did you spend on this assignment?**

2-3 hours for parts 1 and 2, 3 hours for parts 3 and 4, 1 hour writeup. 

**Do you have any feedback for this assignment?**

Q4 took a lot longer than it should've due to confusion over what was being asked: a diagram would've been nice to explain the approximation.
