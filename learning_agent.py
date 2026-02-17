from environment_config import *

def all_clean(env):
    return all(v == "Clean" for v in env.values())

# ----- Q-learning params -----
alpha = 0.1
gamma = 0.9
epsilon = 0.2  # start more exploratory
epsilon_decay = 0.98

# State = (room_name, room_status)
ACTIONS = ["Clean", "Move"]
q_table = {}

def get_Q(state):
    if state not in q_table:
        q_table[state] = {a: 0.0 for a in ACTIONS}
    return q_table[state]

def select_action(state, eps):
    if random.random() < eps:
        return random.choice(ACTIONS)
    Qs = get_Q(state)
    return max(Qs, key=Qs.get)

def step_env(env, agent_idx, action):
    room = rooms[agent_idx]
    status = env[room]
    reward = 0
    next_env = env.copy()
    next_agent_idx = agent_idx

    if action == "Clean":
        if status == "Dirty":
            next_env[room] = "Clean"
            reward = +1
        else:
            reward = -0.2  # small penalty for useless clean
    elif action == "Move":
        next_agent_idx = (agent_idx + 1) % len(rooms)
        reward = -0.05  # small step cost to encourage faster finishing

    done = all_clean(next_env)
    if done:
        reward += +1  # bonus for finishing

    return next_env, next_agent_idx, reward, done

fig, ax = plt.subplots()

def update(frame):
    global environment, agent_index, running, epsilon
    if not running:
        return

    # ----- build current state -----
    room = rooms[agent_index]
    state = (room, environment[room])

    # ----- ε-greedy action -----
    action = select_action(state, epsilon)

    # ----- apply action to world (get next state, reward) -----
    next_env, next_agent_idx, reward, done = step_env(environment, agent_index, action)

    # ----- compute target -----
    next_room = rooms[next_agent_idx]
    next_state = (next_room, next_env[next_room])
    next_max = 0.0 if done else max(get_Q(next_state).values())

    # ----- Q update -----
    Qs = get_Q(state)
    old = Qs[action]
    Qs[action] = old + alpha * (reward + gamma * next_max - old)

    # ----- commit transition -----
    environment = next_env
    agent_index = next_agent_idx
    epsilon *= epsilon_decay

    # ----- draw -----
    ax.clear()
    ax.set_xlim(0,3); 
    ax.set_ylim(0,3)
    ax.set_xticks([]); 
    ax.set_yticks([])
    ax.set_title(f"Step {frame} | Room={room} | Action={action} | R={reward:.2f}")

    for r, s in environment.items():
        x, y = room_positions[r]
        color = 'green' if s == "Clean" else 'red'
        ax.add_patch(patches.Rectangle((x, y), 1, 1, linewidth=1, edgecolor='black', facecolor=color))
        ax.text(x + 0.5, y + 0.6, r, ha='center', va='center', color='white', weight='bold')
        ax.text(x + 0.5, y + 0.3, s, ha='center', va='center', color='white')

    ax.add_patch(patches.Circle((room_positions[rooms[agent_index]][0]+0.5,
                                  room_positions[rooms[agent_index]][1]+0.5),
                                 0.1, color='blue'))
    

    if done:
        running = False
        ax.set_title(ax.get_title() + " | DONE")

if __name__ == '__main__':
    ani = FuncAnimation(fig, update, frames=50, repeat=False)
    plt.tight_layout()
    plt.show()
    # ani.save("animation.gif", writer="pillow", fps=2)
