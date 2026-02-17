from environment_config import *

def utility(state):
    return list(state.values()).count("Clean")

def utility_base_agent(perception):
    if perception == "Dirty":
        return "Clean"

    # Simulate moving
    next_agent_index = (agent_index + 1) % len(rooms)
    next_room = rooms[next_agent_index]

    # If next room is dirty, move
    if environment[next_room] == "Dirty":
        return "Move"
    
    if all(status == "Clean" for status in environment.values()):
        return "Stop"
    
    return "Move"

fig, ax = plt.subplots(figsize=(12, 8))

def update(step):
    global agent_index, environment
    
    ax.clear()
    ax.set_ylim(0, 3)
    ax.set_xlim(0, 3)
    ax.set_xticks([])
    ax.set_yticks([])

    current_room = rooms[agent_index]
    current_state = environment[current_room]
    action = utility_base_agent(current_state)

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
        agent_index = (agent_index + 1) % len(rooms)

if __name__ == "__main__":
    ani = FuncAnimation(fig, update, frames=20, interval=1000, repeat=False, cache_frame_data=False)
    plt.tight_layout()
    plt.show() 