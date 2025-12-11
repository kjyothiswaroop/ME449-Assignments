import tkinter as tk
from tkinter import ttk
from ur5_execution import UR5Execution
import numpy as np

class UR5GUI:

    def __init__(self):
        self.root = tk.Tk()
        self.root.title("UR5 Trajectory Input")

        # ----------------------
        # Tstart Matrix (4x4)
        # ----------------------
        tk.Label(self.root, text="Tstart (4x4 SE3 Matrix)").grid(row=0, column=0, columnspan=4, pady=(10, 0))
        self.Tstart_entries = []
        for r in range(4):
            row_entries = []
            for c in range(4):
                e = tk.Entry(self.root, width=5)
                e.grid(row=r+1, column=c, padx=2, pady=2)
                e.insert(0, "1" if r == c else "0")
                row_entries.append(e)
            self.Tstart_entries.append(row_entries)

        # ----------------------
        # Tend Matrix (4x4)
        # ----------------------
        tk.Label(self.root, text="Tend (4x4 SE3 Matrix)").grid(row=5, column=0, columnspan=4, pady=(10, 0))
        self.Tend_entries = []
        for r in range(4):
            row_entries = []
            for c in range(4):
                e = tk.Entry(self.root, width=5)
                e.grid(row=r+6, column=c, padx=2, pady=2)
                e.insert(0, "1" if r == c else "0")
                row_entries.append(e)
            self.Tend_entries.append(row_entries)

        # ----------------------
        # Initial Joint Angles
        # ----------------------
        tk.Label(self.root, text="Initial Joint Angles (6 values)").grid(row=10, column=0, columnspan=4, pady=(10,0))
        self.init_q_entry = tk.Entry(self.root, width=40)
        self.init_q_entry.insert(0, "0 0 0 0 0 0")
        self.init_q_entry.grid(row=11, column=0, columnspan=4, pady=2)

        # ----------------------
        # Duration
        # ----------------------
        tk.Label(self.root, text="Duration (seconds)").grid(row=12, column=0, columnspan=2, pady=(10,0))
        self.duration_entry = tk.Entry(self.root, width=10)
        self.duration_entry.insert(0, "5")
        self.duration_entry.grid(row=12, column=2, pady=2)

        # ----------------------
        # Trajectory type
        # ----------------------
        tk.Label(self.root, text="Trajectory Type").grid(row=13, column=0, columnspan=2, pady=(10,0))
        self.traj_type_var = tk.StringVar()
        self.traj_type_dropdown = ttk.Combobox(
            self.root,
            textvariable=self.traj_type_var,
            values=["screw_cubic", "screw_quintic", "cartesian_cubic", "cartesian_quintic"]
        )
        self.traj_type_dropdown.current(0)
        self.traj_type_dropdown.grid(row=13, column=2, pady=2)

        # ----------------------
        # Run Button
        # ----------------------
        tk.Button(self.root, text="Run", command=self.run, width=20).grid(row=14, column=0, columnspan=4, pady=(10,10))

        self.root.mainloop()

    # Convert entry grid into 4x4 numpy matrix
    def get_matrix(self, entry_grid):
        M = np.zeros((4, 4))
        for r in range(4):
            for c in range(4):
                try:
                    M[r, c] = float(entry_grid[r][c].get())
                except ValueError:
                    raise ValueError(f"Invalid number at T[{r},{c}]")
        return M

    def run(self):
        Tstart = self.get_matrix(self.Tstart_entries)
        Tend = self.get_matrix(self.Tend_entries)
        init_q = np.array([float(x) for x in self.init_q_entry.get().split()])
        duration = float(self.duration_entry.get())
        traj_type = self.traj_type_var.get()

        print("Tstart:\n", Tstart)
        print("Tend:\n", Tend)
        print("Initial joint angles:", init_q)
        print("Duration:", duration)
        print("Trajectory type:", traj_type)

        executor = UR5Execution(np.array(Tstart), np.array(Tend), traj_type, duration, init_q)
        executor.run()


if __name__ == "__main__":
    UR5GUI()
