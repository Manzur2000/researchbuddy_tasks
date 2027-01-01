
import mujoco
import numpy as np

model = mujoco.MjModel.from_xml_path("gripper.xml")
data = mujoco.MjData(model)


def reset_cube(x, y):
    mujoco.mj_resetData(model, data)
    j = model.joint("cube_free").qposadr[0]
    data.qpos[j:j+3] = [x, y, .025]
    mujoco.mj_forward(model, data)


def phase(z, closure, seconds):
    start = data.ctrl.copy()
    target = np.array([z, closure, closure])
    steps = round(seconds / model.opt.timestep)
    heights = []

    for k in range(steps):
        a = min(1.0, (k + 1) / max(1, steps * .6))
        data.ctrl[:] = start + a * (target - start)
        mujoco.mj_step(model, data)
        heights.append(float(data.body("cube").xpos[2]))

    return heights


def contact_flags():
    cube_id = model.geom("cube_geom").id
    left_id = model.geom("left_pad").id
    right_id = model.geom("right_pad").id

    left_contact = False
    right_contact = False

    for i in range(data.ncon):
        c = data.contact[i]
        pair = {c.geom1, c.geom2}

        if pair == {cube_id, left_id}:
            left_contact = True

        if pair == {cube_id, right_id}:
            right_contact = True

    return left_contact, right_contact


def grasp_success(initial_z, hold_heights):
    if len(hold_heights) == 0:
        return False

    return bool(min(hold_heights) >= initial_z + .05)


def run_trial(x, y):
    reset_cube(x, y)

    heights = phase(0, 0, .4)
    initial_z = float(data.body("cube").xpos[2])

    heights += phase(-.08, 0, .8)
    heights += phase(-.08, .03, .6)

    left_close, right_close = contact_flags()

    heights += phase(.10, .03, .9)

    hold = phase(.10, .03, .4)
    heights += hold

    left_contact, right_contact = contact_flags()

    return {
        "x": x,
        "y": y,
        "initial_z": initial_z,
        "final_z": hold[-1],
        "min_hold_z": min(hold),
        "left_contact": left_contact,
        "right_contact": right_contact,
        "left_close": left_close,
        "right_close": right_close,
        "success": grasp_success(initial_z, hold),
        "heights": heights
    }


if __name__ == "__main__":

    assert grasp_success(.025, [.08, .09, .085])
    assert not grasp_success(.025, [.09, .04, .025])
    assert not grasp_success(.025, [])

    print("Evaluator tests passed.")

    result = run_trial(0.0, 0.0)

    for key, value in result.items():
        if key != "heights":
            print(key, ":", value)
