"""
Recreate the two Gantt charts used in Assignment 3.
Requirements: Python 3, matplotlib, pandas (pandas is used only for date handling).
Install: python -m pip install matplotlib pandas
Run: python generate_gantt_charts.py

Note: The original PNGs from the Word document are also supplied in this package.
This script recreates the charts from the schedule information documented in the assignment.
"""
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime

def dt(s):
    return datetime.strptime(s, "%Y-%m-%d")

def plot_gantt(tasks, title, filename, x_start, x_end):
    fig, ax = plt.subplots(figsize=(12, 6))
    for i, (label, start, end) in enumerate(tasks):
        start_dt, end_dt = dt(start), dt(end)
        ax.barh(i, (end_dt - start_dt).days + 1, left=start_dt, height=0.55)
    ax.set_yticks(range(len(tasks)))
    ax.set_yticklabels([t[0] for t in tasks])
    ax.invert_yaxis()
    ax.set_xlim(dt(x_start), dt(x_end))
    ax.xaxis.set_major_locator(mdates.WeekdayLocator(interval=1))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%d %b"))
    ax.grid(axis="x", linestyle="--", alpha=0.45)
    ax.set_title(title)
    ax.set_xlabel("2026 schedule")
    fig.autofmt_xdate()
    fig.tight_layout()
    fig.savefig(filename, dpi=220, bbox_inches="tight")
    plt.close(fig)

milestones = [
    ("Milestone 1: Requirements", "2026-09-14", "2026-09-27"),
    ("Milestone 2: Modeling", "2026-10-05", "2026-10-18"),
    ("Milestone 3: Design & Architecture", "2026-11-25", "2026-12-06"),
]

milestone3_tasks = [
    ("Review Milestone 1 and 2 models", "2026-11-25", "2026-11-26"),
    ("Sequence diagrams (SD-1 to SD-4)", "2026-11-27", "2026-11-30"),
    ("State machine diagrams", "2026-11-27", "2026-11-30"),
    ("Context diagram and DFDs (Level 0, 1)", "2026-11-28", "2026-12-01"),
    ("Architecture (layered, MVC, deployment)", "2026-11-30", "2026-12-02"),
    ("Test plan and sample test cases", "2026-12-01", "2026-12-03"),
    ("Version control setup and commits", "2026-11-26", "2026-12-05"),
    ("Project planning report", "2026-12-02", "2026-12-04"),
    ("Merge, review and final document", "2026-12-04", "2026-12-05"),
    ("Final submission", "2026-12-06", "2026-12-06"),
]

plot_gantt(
    milestones,
    "Project Schedule: Milestones 1 to 3",
    "Gantt_Overall_Milestones_recreated.png",
    "2026-09-01", "2026-12-10"
)
plot_gantt(
    milestone3_tasks,
    "Milestone 3 Schedule (25 Nov 2026 to 06 Dec 2026)",
    "Gantt_Milestone_3_Tasks_recreated.png",
    "2026-11-24", "2026-12-07"
)
print("Created both Gantt chart PNG files.")
