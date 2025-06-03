import os
import numpy as np
import matplotlib.pyplot as plt
from spatialmath import SE3
from spatialmath.base import trnorm
from roboticstoolbox import ERobot
from scipy.spatial.transform import Rotation as Rot
import roboticstoolbox as rtb
import pytransform3d.trajectories as ptr
from movement_primitives.dmp import CartesianDMP


def build_T_goal(pos: np.ndarray, side: str = 'left') -> SE3:
    pos = np.asarray(pos)
    assert pos.shape == (3,)
    R_BASE = np.array([
        [-1.99960008e-02,  1.99960008e-02, -9.99600080e-01],
        [ 9.99800040e-01,  1.99960008e-04, -1.99960008e-02],
        [-1.99960008e-04, -9.99800040e-01, -1.99960008e-02]
    ])
    side = side.lower()
    if side == 'right':
        R_mod = Rot.from_euler('y', 180, degrees=True).as_matrix()
    elif side == 'front':
        R_mod = Rot.from_euler('y', 90, degrees=True).as_matrix()
    elif side == 'oblique':
        R_mod = Rot.from_euler('y', 45, degrees=True).as_matrix()
    else:
        R_mod = np.eye(3)
    R_goal = R_BASE @ R_mod
    T = np.eye(4)
    T[:3, :3] = R_goal
    T[:3, 3] = pos
    return SE3(trnorm(T))


def make_quaternions_continuous(Q):
    Q_cont = Q.copy()
    for i in range(1, len(Q)):
        if np.dot(Q_cont[i], Q_cont[i-1]) < 0:
            Q_cont[i] = -Q_cont[i]
    return Q_cont


# === SETUP ===
print("[INFO] Caricamento robot...")
robot = ERobot.URDF('/Users/alessandro/Desktop/tiago_robot.urdf')
dataset_root = "/Users/alessandro/Desktop/task3/data"

# Inizio e fine desiderati
posizione_iniziale = np.array([0.6, 0.10, 0.72])
posizione_finale   = np.array([0.61, -0.10, 0.72])
T_start = build_T_goal(posizione_iniziale, side='left')
T_goal  = build_T_goal(posizione_finale,   side='front')

# === RICERCA DELLA COMBINAZIONE MIGLIORE ===
print("[INFO] Ricerca combinazione migliore...")
min_dist = float('inf')
selected_folder = None
for folder in os.listdir(dataset_root):
    if '-' not in folder: continue
    _, place_id = folder.split('-')
    path_place = os.path.join(dataset_root, folder, f"place_{place_id}_rep1.txt")
    if not os.path.exists(path_place): continue
    try:
        q_start = np.loadtxt(path_place, skiprows=1)[0, 1:]   # inizio = pick
        q_end   = np.loadtxt(path_place, skiprows=1)[-1, 1:]  # fine = place
        T1 = robot.fkine(np.concatenate([[0.35], q_start]))
        T2 = robot.fkine(np.concatenate([[0.35], q_end]))
        d_start = np.linalg.norm(T1.t - T_start.t)
        d_goal  = np.linalg.norm(T2.t - T_goal.t)
        if d_start + d_goal < min_dist:
            min_dist = d_start + d_goal
            selected_folder = folder
    except:
        continue

if selected_folder is None:
    raise RuntimeError("Nessuna combinazione trovata.")

print(f"[INFO] Combinazione selezionata: {selected_folder}")

# === CARICAMENTO E MEDIA DELLA TRAIETTORIA ===
base_path = os.path.join(dataset_root, selected_folder)
place_id = selected_folder.split('-')[1]
q1 = np.loadtxt(os.path.join(base_path, f"place_{place_id}_rep1.txt"), skiprows=1)[:, 1:]
q2 = np.loadtxt(os.path.join(base_path, f"place_{place_id}_rep2.txt"), skiprows=1)[:, 1:]
min_len = min(len(q1), len(q2))
q_demo = 0.5 * (q1[:min_len] + q2[:min_len])
q_demo_full = np.hstack([np.full((q_demo.shape[0], 1), 0.35), q_demo])

# === DMP TRAINING ===
T_demo = [robot.fkine(q).A for q in q_demo_full]
Y = ptr.pqs_from_transforms(T_demo)
Y[:, 3:7] = make_quaternions_continuous(Y[:, 3:7])
Y[:, 3:7] /= np.linalg.norm(Y[:, 3:7], axis=1, keepdims=True)

n_interp = 100
dt = 0.05
execution_time = dt * (n_interp - 1)
T_vec = np.linspace(0, execution_time, len(Y))
dmp = CartesianDMP(execution_time=execution_time, dt=dt, n_weights_per_dim=25)
dmp.imitate(T_vec, Y)
start_pq = ptr.pqs_from_transforms(T_start.A)
goal_pq  = ptr.pqs_from_transforms(T_goal.A)
dmp.configure(start_y=start_pq, goal_y=goal_pq)

# === GENERAZIONE DELLA TRAIETTORIA DMP CON 50 STEP ===
n_interp = 100
print("[INFO] Generazione traiettoria DMP...")
_, Y_gen = dmp.open_loop()
Y_gen[:, 3:7] = make_quaternions_continuous(Y_gen[:, 3:7])
trajectory = ptr.transforms_from_pqs(Y_gen)

# === IK ===
q_traj = []
q0 = np.concatenate([[0.35], q_demo[0]])
for T in trajectory:
    for trial in range(3):
        sol = robot.ikine_LM(SE3(T), q0=q0, joint_limits=True, seed=trial)
        if sol.success:
            q0 = sol.q
            q_traj.append(q0)
            break
    else:
        q_traj.append(q0)

q_traj = np.array(q_traj)

# === PLOT ===
fig, ax = plt.subplots()
for i in range(q_traj.shape[1]):
    ax.plot(q_traj[:, i], label=f'q{i+1}')
ax.set_xlabel('Time step')
ax.set_ylabel('Joint angle (rad)')
ax.set_title("Configurazioni giunti")
ax.legend()
plt.tight_layout()
plt.show()

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
for q in q_traj:
    T = robot.fkine(q)
    o = T.t
    R = T.R
    ax.quiver(*o, *R[:, 0], color='r', length=0.05)
    ax.quiver(*o, *R[:, 1], color='g', length=0.05)
    ax.quiver(*o, *R[:, 2], color='b', length=0.05)
ax.set_title("Terne lungo la traiettoria")
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
plt.tight_layout()
plt.show()








# === PLOT COMPARATIVO DELLE TRAIETTORIE ===
print("[INFO] Plot comparativo traiettoria generata vs originale...")

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# --- Traiettoria generata (in blu) ---
generated_positions = np.array([T[:3, 3] for T in trajectory])
ax.plot(generated_positions[:, 0], generated_positions[:, 1], generated_positions[:, 2],
        label='Traiettoria generata', color='blue')

# --- Traiettoria originale (in rosso) ---
original_positions = np.array([T[:3, 3] for T in T_demo])
ax.plot(original_positions[:, 0], original_positions[:, 1], original_positions[:, 2],
        label='Traiettoria originale', color='red', linestyle='dashed')

# --- Punti desiderati: start (cerchio verde) e goal (X verde) ---
ax.scatter(*T_start.t, color='green', marker='o', s=80, label='Start desiderato')
ax.scatter(*T_goal.t,  color='green', marker='x', s=80, label='Goal desiderato')

# --- Impostazioni ---
ax.set_title("Confronto traiettoria generata vs dimostrazione originale")
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")
ax.legend()
plt.tight_layout()
plt.show()






# === ANIMAZIONE ===
print("[INFO] Animazione robot...")
robot.plot(q_traj, backend='pyplot', block=True, dt=0.025)