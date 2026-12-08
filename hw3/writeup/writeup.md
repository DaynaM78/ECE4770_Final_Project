<!---
If you're new to markdown, check out this reference: https://www.markdownguide.org/basic-syntax/
-->

# Writeup

## Q0. Gyroscope Tuning (10 pts)

Untuned gyro:

![Untuned gyro reading graph from Foxglove. Make sure your screenshots are at this path](./untuned_gyro.png)

Tuned gyro:

![Tuned gyro reading graph from Foxglove. Make sure your screenshots are at this path](./tuned_gyro.png)


## Q2.1
<!-- Don't worry if these videos don't render. This is here as a reminder for you to include the videos at the correct file path!! -->
<h3>Good Start Video</h3>
<video src="https://github.com/user-attachments/assets/6dfabc3e-3397-4c30-a508-aa41df9e21de" width="640" height="360" controls></video>

<h3>Bad Start Video</h3>
<video src="https://github.com/user-attachments/assets/8a27ad73-c376-4672-99c1-ed69cce10845" width="640" height="360" controls></video>

<h3>Driving Around Video</h3>
<video src="https://github.com/user-attachments/assets/c0b0105c-b91f-4ca5-b9c9-d32ee4c75e17" width="640" height="360" controls></video>


## Q3.2

**How did the odometry only localization compare to the particle filter? Why would we expect the particle filter to perform better?**

The odometry only localization was worse than the particle filter as it became heavily desynchronized from the actual position and orientation as more movement occurred. Meanwhile, the particle filter was much more accurate as the robot moved and remained in place.  
We should expect the particle filter to perform better since it is using LIDAR sensor information to update the estimated position and orientation, while the odometry has no sensor information. Movement always adds uncertainty since inputted movements will never be perfectly executed in the real world. With no correction step in odometry only localization, the position desynchronizes, while in the particle filter there is a correction step that updates the position based on observation.

## AI usage (-12 pts if incomplete)
**Did you use AI for this assignment? If so, how was it used? Eiher state "no AI was used" or explain *how* it was used. Failure to complete this section will result in 10% of your grade being lost**

no AI was used

## Feedback

**How much time did you spend on this assignment?** 
We spent around 8 hours as a group. The last day was the longest.

**Do you have any feedback for this assignment?**



