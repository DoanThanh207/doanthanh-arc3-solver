import json
import numpy as np
import os
from glob import glob
from abc import ABC, abstractmethod

class Transform(ABC):
    @abstractmethod
    def apply(self, grid):
        pass

    @abstractmethod
    def fit(self, train_pairs):
        """Returns True if this transform works for all train pairs."""
        pass

class IdentityTransform(Transform):
    def apply(self, grid):
        return grid
    
    def fit(self, train_pairs):
        return all(np.array_equal(p['input'], p['output']) for p in train_pairs)

class RotateTransform(Transform):
    def __init__(self, k=1):
        self.k = k # number of 90-degree rotations

    def apply(self, grid):
        return np.rot90(grid, k=self.k).tolist()
    
    def fit(self, train_pairs):
        for k in [1, 2, 3]:
            if all(np.array_equal(np.rot90(p['input'], k=k), p['output']) for p in train_pairs):
                self.k = k
                return True
        return False

class FlipTransform(Transform):
    def __init__(self, axis=0):
        self.axis = axis # 0 for vertical, 1 for horizontal

    def apply(self, grid):
        return np.flip(grid, axis=self.axis).tolist()
    
    def fit(self, train_pairs):
        for axis in [0, 1]:
            if all(np.array_equal(np.flip(p['input'], axis=axis), p['output']) for p in train_pairs):
                self.axis = axis
                return True
        return False

class ColorMapTransform(Transform):
    def __init__(self):
        self.mapping = {}

    def apply(self, grid):
        grid_arr = np.array(grid)
        mapped = np.vectorize(lambda x: self.mapping.get(x, x))(grid_arr)
        return mapped.tolist()
    
    def fit(self, train_pairs):
        self.mapping = {}
        for pair in train_pairs:
            in_grid = np.array(pair['input'])
            out_grid = np.array(pair['output'])
            if in_grid.shape != out_grid.shape:
                return False
            for val_in, val_out in zip(in_grid.flat, out_grid.flat):
                if val_in in self.mapping and self.mapping[val_in] != val_out:
                    return False
                self.mapping[val_in] = val_out
        return True

class PatternSolver:
    def __init__(self):
        self.candidate_transforms = [
            IdentityTransform(),
            RotateTransform(),
            FlipTransform(),
            ColorMapTransform()
        ]

    def solve(self, task):
        # 1. Detect Pattern (Fit)
        best_transform = None
        for transform in self.candidate_transforms:
            if transform.fit(task['train']):
                best_transform = transform
                break
        
        # 2. Apply Transform
        predictions = []
        for test_pair in task['test']:
            if best_transform:
                output_grid = best_transform.apply(test_pair['input'])
            else:
                # Default fallback: return input
                output_grid = test_pair['input']
            predictions.append(output_grid)
        
        return predictions

def main():
    solver = PatternSolver()
    base_dir = "D:/DEV/Kaggle/arc_agi_2_tasks/data/training"
    task_files = glob(os.path.join(base_dir, "*.json"))[:20] # Test more tasks
    
    correct = 0
    total = 0
    
    print(f"--- Running PatternSolver on {len(task_files)} tasks ---")
    
    for task_file in task_files:
        with open(task_file, 'r') as f:
            task = json.load(f)
        
        predictions = solver.solve(task)
        
        for i, pred in enumerate(predictions):
            total += 1
            if 'output' in task['test'][i]:
                if pred == task['test'][i]['output']:
                    correct += 1
                    print(f"Task {os.path.basename(task_file)}: ✅ Correct!")
                else:
                    print(f"Task {os.path.basename(task_file)}: ❌ Incorrect.")
            else:
                print(f"Task {os.path.basename(task_file)}: Prediction generated.")

    print(f"\nAccuracy: {correct}/{total} ({correct/total*100:.2f}%)")

if __name__ == "__main__":
    main()
