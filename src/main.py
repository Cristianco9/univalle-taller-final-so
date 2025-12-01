"""
OS Task Manager Simulator with Bakery Algorithm
"""

import tkinter as tk
from tkinter import ttk
import threading
import time
import random

try:
    import psutil
except:
    psutil = None


# -------------------------
# Bakery Lock
# -------------------------
class BakeryLock:

    def __init__(self, n):
        self.n = n
        self.choosing = [False] * n
        self.number = [0] * n

    def lock(self, pid):
        self.choosing[pid] = True
        max_num = max(self.number)
        self.number[pid] = max_num + 1
        self.choosing[pid] = False

        for j in range(self.n):
            if j == pid:
                continue
            while self.choosing[j]:
                time.sleep(0.001)
            while self.number[j] != 0 and (
                self.number[j] < self.number[pid]
                or (self.number[j] == self.number[pid] and j < pid)
            ):
                time.sleep(0.001)

    def unlock(self, pid):
        self.number[pid] = 0


# -------------------------
# Shared State
# -------------------------
class SharedState:

    def __init__(self):
        self.states = ["STOPPED"] * 3
        self.metrics = [""] * 3
        self.lock = threading.Lock()

    def set_state(self, pid, state):
        with self.lock:
            self.states[pid] = state

    def set_metrics(self, pid, text):
        with self.lock:
            self.metrics[pid] = text

    def get_snapshot(self):
        with self.lock:
            return list(self.states), list(self.metrics)


# -------------------------
# Simulated Process
# -------------------------
class SimulatedProcess:

    def __init__(self, pid, name, bakery, shared, simulate_psutil=False):
        self.pid = pid
        self.name = name
        self.bakery = bakery
        self.shared = shared
        self.simulate = simulate_psutil or psutil is None

        self._stop_event = threading.Event()
        self.thread = None

    def start(self):
        if self.thread and self.thread.is_alive():
            return
        self._stop_event.clear()
        self.thread = threading.Thread(target=self._loop, daemon=True)
        self.thread.start()

    def stop(self):
        self._stop_event.set()
        if self.thread:
            self.thread.join(timeout=1)
        self.shared.set_state(self.pid, "STOPPED")
        self.shared.set_metrics(self.pid, "")

    def _get_metrics(self):
        if self.simulate:
            if self.name == "CPU":
                return f"CPU Usage: {random.uniform(1,80):.1f}%"
            elif self.name == "RAM":
                return (
                    f"Total RAM: 8.00 GB\n"
                    f"Used RAM: {random.uniform(1,6):.2f} GB\n"
                    f"Free RAM: {random.uniform(1,4):.2f} GB"
                )
            else:
                return (
                    f"Total Disk: 256 GB\n"
                    f"Used Disk: {random.uniform(20,200):.1f} GB\n"
                    f"Free Disk: {random.uniform(10,200):.1f} GB"
                )
        else:
            try:
                if self.name == "CPU":
                    return f"CPU Usage: {psutil.cpu_percent(interval=1):.1f}%"
                elif self.name == "RAM":
                    vm = psutil.virtual_memory()
                    return (
                        f"Total RAM: {vm.total/(1024**3):.2f} GB\n"
                        f"Used RAM: {vm.used/(1024**3):.2f} GB\n"
                        f"Available RAM: {vm.available/(1024**3):.2f} GB"
                    )
                else:
                    du = psutil.disk_usage("/") if psutil else None
                    return (
                        f"Total Disk: {du.total/(1024**3):.2f} GB\n"
                        f"Used Disk: {du.used/(1024**3):.2f} GB\n"
                        f"Free Disk: {du.free/(1024**3):.2f} GB"
                    )
            except:
                return "(metric error)"

    def _loop(self):
        while not self._stop_event.is_set():

            self.shared.set_state(self.pid, "REQUESTING")

            self.bakery.lock(self.pid)
            self.shared.set_state(self.pid, "IN-CS")

            metrics = self._get_metrics()
            self.shared.set_metrics(self.pid, metrics)

            t0 = time.time()
            while time.time() - t0 < 1.0 and not self._stop_event.is_set():
                time.sleep(0.05)

            self.bakery.unlock(self.pid)
            self.shared.set_state(self.pid, "WAITING")

            t1 = time.time()
            while time.time() - t1 < 0.8 and not self._stop_event.is_set():
                time.sleep(0.05)

        self.shared.set_state(self.pid, "STOPPED")
        self.shared.set_metrics(self.pid, "")


# -------------------------
# GUI
# -------------------------
class TaskManagerGUI:

    def __init__(self, root):
        self.root = root
        self.root.title("OS Task Manager - Bakery Algorithm")
        self.root.geometry("490x610")
        self.root.configure(bg="#e9eef3")

        self.shared = SharedState()
        self.bakery = BakeryLock(3)

        self.processes = [
            SimulatedProcess(0, "CPU", self.bakery, self.shared),
            SimulatedProcess(1, "RAM", self.bakery, self.shared),
            SimulatedProcess(2, "Storage", self.bakery, self.shared),
        ]

        self._build_ui()
        self._update_ui()

    def _build_ui(self):

        title = tk.Label(
            self.root,
            text="OS Task Manager Simulator",
            font=("Segoe UI", 18, "bold"),
            bg="#e9eef3",
            fg="#1e3d59"
        )
        title.pack(pady=8)

        main = tk.Frame(self.root, bg="#e9eef3")
        main.pack(fill="both", expand=True)

        left = tk.Frame(main, bg="#e9eef3")
        left.grid(row=0, column=0, sticky="n", padx=10)

        right = tk.Frame(main, bg="#e9eef3")
        right.grid(row=0, column=1, sticky="n", padx=10)

        # --------------------
        # PROCESS CONTROL CARDS
        # --------------------
        for proc in self.processes:
            card = tk.Frame(left, bg="white", bd=1, relief="solid", padx=10, pady=10)
            card.pack(fill="x", pady=8)

            tk.Label(card, text=proc.name, font=("Segoe UI", 14, "bold"),
                    bg="white", fg="#0d6efd").pack(anchor="w")

            btns = tk.Frame(card, bg="white")
            btns.pack(anchor="w", pady=(8,0))

            tk.Button(
                btns, text="Start", width=8,
                bg="#198754", fg="white",
                command=lambda p=proc: self._start(p)
            ).pack(side="left", padx=(0,6))

            tk.Button(
                btns, text="Stop", width=8,
                bg="#dc3545", fg="white",
                command=lambda p=proc: self._stop(p)
            ).pack(side="left")

        # --------------------
        # METRICS PANEL
        # --------------------
        metric_section = tk.Frame(right, bg="#e9eef3")
        metric_section.pack()

        self.metric_labels = []

        for proc in self.processes:
            mc = tk.Frame(metric_section, bg="white", bd=1, relief="solid",
                        padx=10, pady=10, width=290, height=110)
            mc.pack_propagate(False)
            mc.pack(fill="none", pady=8)

            tk.Label(mc, text=f"{proc.name} Metrics", font=("Segoe UI",12,"bold"),
                    bg="white", fg="#0d6efd").pack(anchor="w")

            ml = tk.Label(mc, text="(No data)", font=("Consolas",10),
                        bg="white", justify="left", anchor="nw")
            ml.pack(anchor="w", pady=(6,0))

            self.metric_labels.append(ml)

        # --------------------
        # BAKERY STATUS
        # --------------------
        bakery = tk.Frame(self.root, bg="white", bd=1, relief="solid", padx=10, pady=10)
        bakery.pack(fill="x", padx=14, pady=5)

        tk.Label(bakery, text="Bakery Lock Status",
                font=("Segoe UI",12,"bold"), bg="white", fg="#0d6efd").pack(anchor="w")

        self.state_labels = []
        for proc in self.processes:
            lbl = tk.Label(bakery, text=f"{proc.name}: STOPPED",
                        font=("Segoe UI",10), bg="white", anchor="w")
            lbl.pack(fill="x", pady=2)
            self.state_labels.append(lbl)

        # --------------------
        # FOOTER
        # --------------------
        footer = tk.Label(
            self.root,
            text="Developed for OS concurrency simulation • Lamport's Bakery Algorithm",
            font=("Segoe UI", 9),
            bg="#e9eef3",
            fg="#6c757d"
        )
        footer.pack(pady=6)

    def _start(self, proc):
        proc.start()

    def _stop(self, proc):
        proc.stop()

    def _update_ui(self):
        states, metrics = self.shared.get_snapshot()

        for i, st in enumerate(states):
            if st == "IN-CS":
                color = "#198754"
            elif st in ("REQUESTING", "WAITING"):
                color = "#fd7e14"
            else:
                color = "#dc3545"

            self.state_labels[i].config(
                text=f"{self.processes[i].name}: {st}",
                fg=color
            )

        for i, m in enumerate(metrics):
            self.metric_labels[i].config(text=m if m else "(No data)")

        self.root.after(300, self._update_ui)


# -------------------------
# Main
# -------------------------
def main():
    root = tk.Tk()
    TaskManagerGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()