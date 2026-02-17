import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.animation import FuncAnimation
import random

environment = {
    "living room": "Clean",
    "kitchen": "Dirty",
    "bedroom": "Clean",
    "bathroom": "Dirty",
    "dining room": "Clean",
    "garage": "Dirty",
    "office": "Clean",
    "hallway": "Dirty",
    "gym": "Clean"
}

room_positions = {
    "living room": (0, 0),
    "kitchen": (1, 0),
    "bedroom": (0, 1),
    "bathroom": (1, 1),
    "dining room": (2, 0),
    "garage": (2, 1),
    "office": (0, 2),
    "hallway": (1, 2),
    "gym": (2, 2)
}

rooms = list(environment.keys())
agent_model = {}
agent_index = 0
running = True

fig, ax = plt.subplots(figsize=(12, 8))

def update(step, agent):
    global agent_index, environment
    
    ax.clear()
    ax.set_ylim(0, 3)
    ax.set_xlim(0, 3)
    ax.set_xticks([])
    ax.set_yticks([])

    current_room = rooms[agent_index]
    current_state = environment[current_room]
    action = agent(current_state)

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

