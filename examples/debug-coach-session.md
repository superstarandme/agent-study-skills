# Example: a debug-coach session

**You:** `ros2 run demo_nodes_cpp talker` says "package 'demo_nodes_cpp' not found". Broken?

**Agent (using `debug-coach`):** Probably not broken — that error usually means the environment is not sourced, or the package is not installed. Smallest check first: run `echo $ROS_DISTRO` and tell me the output.

**You:** Empty.

**Agent:** That rules in the first hypothesis: ROS 2 is not sourced in this terminal. Run `source /opt/ros/<your-distro>/setup.bash`, then retry the talker. One change at a time.

**You:** Works now. It is publishing.

**Agent:** Cause: every new terminal starts without the ROS 2 environment; sourcing registers the packages. Recognize it next time by "package not found" + empty `$ROS_DISTRO`. Log entry for your notes: *package not found → not sourced → source setup.bash*. Want a self-test question on this in 2 days?
