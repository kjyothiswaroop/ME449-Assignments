import numpy as np
import csv
from ur5_plan_control import UR5PlanControl


class UR5Execution:

    def __init__(self, Tstart, Tend, traj_type, duration, init_q):
        self.controller_obj = UR5PlanControl(Tstart, Tend, traj_type, duration, init_q)

    def save_csv(self, filename, header, data):
        """Utility CSV writer."""
        with open(filename, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(header)
            writer.writerows(data)

    def run(self):
        """Run the Controller."""
        q, qdot, tau, lin_err, ang_err, time = self.controller_obj.controller()

        np.savetxt("q_full.csv", q, delimiter=",")
        joint_angle_data = np.column_stack((time, q))
        header_angles = ["time", "theta1", "theta2", "theta3", "theta4", "theta5", "theta6"]
        self.save_csv("joint_angles.csv", header_angles, joint_angle_data)

        error_data = np.column_stack((time, lin_err, ang_err))
        header_errors = ["time", "linear_error", "angular_error"]
        self.save_csv("task_errors.csv", header_errors, error_data)

        torque_data = np.column_stack((time, tau))
        header_torques = ["time", "tau1", "tau2", "tau3", "tau4", "tau5", "tau6"]
        self.save_csv("joint_torques.csv", header_torques, torque_data)

        self.controller_obj.plot_joint_angles(q, time)
        self.controller_obj.plot_joint_torques(tau, time)
        self.controller_obj.plot_task_errors(lin_err, ang_err, time)
