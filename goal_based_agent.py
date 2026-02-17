from environment_config import *

running = True
goal = "Clean all rooms"

def goal_satisfied(env):
    return all(status == 'Clean' for status in env.values())

def goal_based_agent(perception, env):
    if goal_satisfied(env):
        return "Stop"
    elif perception == "Dirty":
        return "Clean"
    else:
        return 'Move'

def pick_next_room_index(current_idx, env):
    """Pick the closest dirty room"""
    dirty_indices = [i for i, r in enumerate(rooms) if env[r] == "Dirty"]
    if not dirty_indices:
        return current_idx
    
    def circular_dist(a, b, n=len(rooms)):
        d = abs(a-b)
        return min(d, n-d)
    
    best = min(dirty_indices, key=lambda i: circular_dist(current_idx, i))
    return best


def update(step):
    global agent_index, running

    if not running:
        return
    
    ax.clear()
    ax.set_ylim(0, 3)
    ax.set_xlim(0, 3)
    ax.set_xticks([])
    ax.set_yticks([])

    current_room = rooms[agent_index]
    current_state = environment[current_room]
    action = goal_based_agent(current_state, environment)

    ax.set_title(f"Step {step} - Agent in {current_room}, ({action})", fontsize=14)

    for room, status in environment.items():
        x, y = room_positions[room]
        color = 'green' if status == "Clean" else "red"
        rect = patches.Rectangle((x, y), 1, 1, linewidth=1, edgecolor='black', facecolor=color)
        ax.add_patch(rect)
        ax.text(x + 0.5, y + 0.5, f"{room}\n{status}", ha='center', va='center', 
                color='white', fontsize=9, wrap=True)

    agent_x, agent_y = room_positions[current_room]
    agent_patch = patches.Circle((agent_x + 0.5, agent_y + 0.5), 0.15, color='blue', zorder=10)
    ax.add_patch(agent_patch)

    # Update environment and agent position
    if action == "Clean":
        environment[current_room] = "Clean"
    elif action == "Move":
        target_idx = pick_next_room_index(agent_index, environment)
        agent_index = target_idx if target_idx != agent_index else (agent_index + 1) % len(rooms)
    elif action == 'Stop':
        running = False

if __name__ == "__main__":
    ani = FuncAnimation(fig, update, frames=20, interval=1000, repeat=False, cache_frame_data=False)
    plt.tight_layout()
    plt.show()

    # ani.save('animation.gif', writer='imagemagick', fps=1)
