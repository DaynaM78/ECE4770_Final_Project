import rospy

from std_msgs.msg import Header
from sensor_msgs.msg import JointState
from geometry_msgs.msg import TwistStamped

# this is b in your equations
WHEEL_SEPARATION = 0.15  # meters

# you'll need this to convert angular velocity into linear velocity
WHEEL_DIAMETER = 0.066  # meters


class forward_kin:
    def __init__(self):
        # subscribe to messages of type JointState on the /joint_states topic
        self.twist_subscription = rospy.Subscriber(
            "joint_states", JointState, self.joint_state_callback
        )

        # publish TwistStamped messages on the /cmd_vel_ground_truth topic
        # TwistStamped differs Twist because it has a header
        self.twist_publisher = rospy.Publisher(
            "cmd_vel_ground_truth", TwistStamped, queue_size=10
        )

    def joint_state_callback(self, msg: JointState):
        # get the velocity associated with each wheel
        try:
            v_left = msg.velocity[msg.name.index("left_wheel")]
            v_right = msg.velocity[msg.name.index("right_wheel")]
        except Exception as e:
            print(e)

        """
        QUESTION 3.1 BEGINS
        """
        # this time we'll be publishing TwistStamped messages instead of just Twist
        # they're pretty much the same, only with a header this time
        # https://docs.ros.org/en/noetic/api/geometry_msgs/html/msg/TwistStamped.html

        # remember that joint states are in rad/s!
        # your equations may be expecting m/s, you'll need to do that conversion

        # calculate linear and angular velocity, then ...
        v_left = v_left* (WHEEL_DIAMETER / 2)
        v_right = v_right* (WHEEL_DIAMETER / 2)
        linear_velocity = (v_left + v_right) / 2
        angular_velocity = (v_right - v_left) / WHEEL_SEPARATION
        self.twiststamped = TwistStamped()
        self.twiststamped.header = Header(stamp=rospy.Time.now(), frame_id="base_link")
        self.twiststamped.twist.linear.x = linear_velocity
        self.twiststamped.twist.angular.z = angular_velocity
        self.twist_publisher.publish(self.twiststamped)
        
        
        """ 
        QUESTION 3.1 ENDS
        """
        pass


def main(args=None):
    # init the node
    rospy.init_node("forward_kin", anonymous=True)
    _ = forward_kin()

    print("Running forward kinematics node...")

    # let ROS handle ROS things
    rospy.spin()


if __name__ == "__main__":
    try:
        main()
    except rospy.ROSInterruptException:
        pass
