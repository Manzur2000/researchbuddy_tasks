
import mujoco
import mujoco.viewer
import numpy as np
import time
from pathlib import Path

model = mujoco.MjModel.from_xml_path("gripper.xml")
data = mujoco.MjData(model)

results_dir = Path("../results")
results_dir.mkdir(exist_ok=True)

log_file = results_dir / "demo_log.txt"


def reset_cube(x, y):
    mujoco.mj_resetData(model, data)

    j = model.joint("cube_free").qposadr[0]
    data.qpos[j:j+3] = [x, y, 0.025]

    mujoco.mj_forward(model, data)


def phase(viewer, z, closure, seconds):
    start = data.ctrl.copy()
    target = np.array([z, closure, closure])

    steps = round(seconds / model.opt.timestep)
    heights = []

    for k in range(steps):
        a = min(1.0, (k + 1) / max(1, steps * 0.6))

        data.ctrl[:] = start + a * (target - start)

        mujoco.mj_step(model, data)

        heights.append(float(data.body("cube").xpos[2]))

        viewer.sync()
        time.sleep(model.opt.timestep)

    return heights


def get_contacts():
    cube = model.geom("cube_geom").id
    left = model.geom("left_pad").id
    right = model.geom("right_pad").id

    lc = False
    rc = False

    for i in range(data.ncon):
        c = data.contact[i]
        pair = {c.geom1, c.geom2}

        if pair == {cube, left}:
            lc = True

        if pair == {cube, right}:
            rc = True

    return lc, rc


def run_demo(viewer, name, x, y):

    reset_cube(x, y)

    phase(viewer, 0, 0, 0.4)

    initial_z = float(data.body("cube").xpos[2])

    phase(viewer, -0.08, 0, 0.8)

    phase(viewer, -0.08, 0.03, 0.6)

    closing_contacts = get_contacts()

    phase(viewer, 0.10, 0.03, 0.9)

    hold = phase(viewer, 0.10, 0.03, 0.4)

    holding_contacts = get_contacts()

    min_z = min(hold)
    final_z = float(data.body("cube").xpos[2])

    success = min_z >= initial_z + 0.05

    report = (
        f"{name}\n"
        f"Position: x={x:.3f}, y={y:.3f}\n"
        f"Initial height: {initial_z:.4f}\n"
        f"Final height: {final_z:.4f}\n"
        f"Minimum hold height: {min_z:.4f}\n"
        f"Closing contacts: {closing_contacts}\n"
        f"Holding contacts: {holding_contacts}\n"
        f"Success: {success}\n"
        "-----------------------------\n"
    )

    print(report)

    with open(log_file, "a") as f:
        f.write(report)

    return success


if __name__ == "__main__":

    with open(log_file, "w") as f:
        f.write("MUJOCO GRASP DEMONSTRATION LOG\n\n")

    with mujoco.viewer.launch_passive(model, data) as viewer:

        print("MuJoCo demonstration started.")

        input("Press ENTER to run successful centred grasp...")

        run_demo(viewer, "SUCCESSFUL GRASP", 0.0, 0.0)

        input(
            "Take a screenshot of the successful grasp. "
            "Press ENTER to continue..."
        )

        run_demo(viewer, "FAILED OFF-CENTRE GRASP", 0.075, 0.0)

        input(
            "Take a screenshot of the failed grasp. "
            "Press ENTER to finish..."
        )

    print("Demonstrations completed.")
    print("Log saved:", log_file)
