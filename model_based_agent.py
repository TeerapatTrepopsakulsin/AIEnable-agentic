from environment_config import *


def model_based_reflex_agent(perception):
    global agent_model
    current_room = rooms[agent_index]
    agent_model[current_room] = perception

    if all(status == "Clean" for status in agent_model.values()) and len(agent_model) == len(rooms):
        return "Stop"
    elif perception == "Dirty":
        return "Clean"
    else:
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
    action = model_based_reflex_agent(current_state)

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
        agent_model[current_room] = "Clean"
    elif action == "Move":
        agent_index = (agent_index + 1) % len(rooms)

if __name__ == "__main__":
    ani = FuncAnimation(fig, update, frames=20, interval=1000, repeat=False, cache_frame_data=False)
    plt.tight_layout()
    plt.show()

    # ani.save('animation.gif', writer='imagemagick', fps=1)
