import json
import matplotlib.pyplot as plt
import numpy as np
import os

def plot_grid(ax, grid, title):
    grid = np.array(grid)
    ax.imshow(grid, cmap='tab10', vmin=0, vmax=9)
    ax.set_title(title)
    ax.set_xticks(np.arange(-.5, grid.shape[1], 1), minor=True)
    ax.set_yticks(np.arange(-.5, grid.shape[0], 1), minor=True)
    ax.grid(which='minor', color='black', linestyle='-', linewidth=1)
    ax.set_xticks([])
    ax.set_yticks([])

def visualize_task(task_path):
    with open(task_path, 'r') as f:
        task = json.load(f)
    
    n_train = len(task['train'])
    n_test = len(task['test'])
    
    fig, axes = plt.subplots(n_train + n_test, 2, figsize=(10, 5 * (n_train + n_test)))
    
    for i, pair in enumerate(task['train']):
        plot_grid(axes[i, 0], pair['input'], f'Train {i} Input')
        plot_grid(axes[i, 1], pair['output'], f'Train {i} Output')
        
    for i, pair in enumerate(task['test']):
        plot_grid(axes[n_train + i, 0], pair['input'], f'Test {i} Input')
        if 'output' in pair:
            plot_grid(axes[n_train + i, 1], pair['output'], f'Test {i} Output')
        else:
            axes[n_train + i, 1].set_title(f'Test {i} Output (Hidden)')
            axes[n_train + i, 1].axis('off')
            
    plt.tight_layout()
    plt.show()
    # Save the figure instead of showing it
    output_path = os.path.basename(task_path).replace('.json', '.png')
    plt.savefig(output_path)
    print(f"Visualization saved to {output_path}")

if __name__ == "__main__":
    # Visualize a sample task
    sample_task = "arc_agi_2_tasks/data/training/007bbfb7.json"
    visualize_task(sample_task)
