# Task 2 – Grasp Failure Detection Using MuJoCo

## Student Information

Name: Mohammad Manzur E Elahi

Assignment: Task 2 – Grasp Failure Detection

ResearchBuddy AI – Medical Robotics & Simulation Lab

## 1. Introduction

This project focuses on detecting successful and failed
robotic grasps using MuJoCo and Python.

A two-finger robotic gripper is used to pick up a cube
from different initial positions. The performance of
the gripper is evaluated using cube height and contact
information.

## 2. Objectives

- Develop a physics-based robotic grasp simulation.
- Detect successful and failed grasps automatically.
- Record cube height and finger contacts.
- Perform 20 reproducible experiments.
- Analyse the effect of cube position on grasp success.

## 3. Software and Libraries

- Python
- MuJoCo 4.2.0
- NumPy
- Pandas
- Matplotlib

## 4. Installation

Create a virtual environment using Python 3.11.

    py -3.11 -m venv .venv

Activate the environment in Windows PowerShell.

    .\.venv\Scripts\Activate.ps1

Install the required libraries.

    python -m pip install -r requirements.txt

## 5. How to Run

Open the project directory and enter the task2 folder.

    cd task2

Run the grasp evaluator tests and centred grasp.

    python grasp.py

Run all 20 experiments.

    python experiment.py

Run the graphical demonstration.

    python demo.py

Press Enter when prompted to observe successful and
failed grasps.

## 6. Methodology

Each experiment consists of five phases.

| Phase | Duration |
|---|---|
| Reset and settle | 0.4 s |
| Descend | 0.8 s |
| Close fingers | 0.6 s |
| Lift | 0.9 s |
| Hold | 0.4 s |

The same control sequence and simulation parameters
are used for all trials.

A random seed of 42 is used for reproducibility.

## 7. Success Criterion

A grasp is considered successful if the cube remains
at least 0.05 metres above its initial centre height
throughout the final 0.4-second holding period.

The minimum holding height is used for evaluation.

Empty holding samples are classified as failure.

Finger contacts are recorded separately at the end
of closing and holding.

## 8. Experimental Results

| Position | Trials | Success | Failure | Success Rate |
|---|---|---|---|---|
| Near-centre | 10 | 10 | 0 | 100% |
| Off-centre | 10 | 0 | 10 | 0% |
| Overall | 20 | 10 | 10 | 50% |

All near-centre trials were successful. All off-centre
trials failed to maintain the required lifting height.

The results show that the initial position of the cube
has a significant effect on grasp performance in this setup.

## 9. Graphical Results

### Cube Height vs Time

![Height vs Time](results/height_vs_time.png)

The successful grasp shows an increase in cube height
which remains above the required threshold during holding.

The failed grasp does not maintain the required height.

### Success Rate Comparison

![Success Rate](results/success_rate.png)

The near-centre group achieved a 100% success rate,
while the off-centre group achieved a 0% success rate.

## 10. Failure Analysis

### Failure Mode 1 – Missed Grasp

In trials 11, 12, 13, 15, 16 and 19, neither finger
was touching the cube at the end of closing.

The gripper failed to establish a grip and could not
lift the cube successfully.

### Failure Mode 2 – Single-Finger Contact

In trials 14, 17, 18 and 20, only one finger was
touching the cube at the end of closing.

The gripper could not establish a stable two-sided
grip. The cube remained on the floor during holding.

## 11. Demonstration
 
[Watch the successful and failed grasps](results/grasp_demo.mp4)


### Successful Grasp

![Successful Grasp](results/demonstrations/successful_grasp.png)

Initial height = 0.0249 m

Final height = 0.2010 m

Holding contacts = True, True

Result = Success

### Failed Grasp

![Failed Grasp](results/demonstrations/failed_grasp.png)

Initial height = 0.0249 m

Final height = 0.0249 m

Holding contacts = False, False

Result = Failure

The demonstration log is available in results/demo_log.txt.

## 12. Evaluator Tests

Three evaluator tests are included in grasp.py.

- Successful lifting test
- Dropping during holding test
- Empty holding samples test

All three tests passed.

## 13. Assumptions

- The cube has a constant size and mass.
- Friction parameters remain unchanged.
- The same motion sequence is used in every trial.
- The initial cube position varies between trials.

## 14. Limitations

The gripper follows a fixed movement sequence and
cannot automatically adjust its position according
to the cube location.

Only one object shape and 20 trials were considered.

The simulation does not include sensor noise or
real-world hardware uncertainties.

## 15. Conclusion

The project successfully implemented an automated
grasp evaluation system using MuJoCo.

The experimental results demonstrate that proper
object alignment is important for reliable grasping.

The overall success rate was 50% across 20 trials.

## 16. AI Assistance

ChatGPT was used to understand the assignment,
review the implementation, verify experimental
results and prepare project documentation.