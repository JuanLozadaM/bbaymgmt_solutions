#Balancing Problem Solution
#author: Juan Lozada
#date: 2025-09-01

#NOTE: Please modify the txt file for any other examples, or leverage the default
#example provided in the file balancing_scale.txt
#NOTE: run example: python3 balancing_scale_solution.py <  balancing_test.txt

import sys
from collections import defaultdict

class Scale:
    def __init__(self, name, left_item, right_item):
        self.name = name
        self.left_item = left_item
        self.right_item = right_item
        self.left_added_mass = 0
        self.right_added_mass = 0

class WeightResult:
    def __init__(self, total_weight, added_mass):
        self.total_weight = total_weight
        self.added_mass = added_mass

def is_scale(item):
    """Check if item is a scale name (starts with letter) or mass (number)"""
    return item[0].isalpha()

def get_mass(item):
    """Get mass value if item is a mass, 0 if it's a scale"""
    if is_scale(item):
        return 0
    return int(item)

def balance_scale(scale_name, scales):
    """Recursively balance a scale and return its total weight"""
    scale = scales[scale_name]
    
    # Calculate weight of left side
    left_mass = get_mass(scale.left_item)
    left_scale_result = None
    if is_scale(scale.left_item):
        left_scale_result = balance_scale(scale.left_item, scales)
        left_mass += left_scale_result.total_weight
    
    # Calculate weight of right side
    right_mass = get_mass(scale.right_item)
    right_scale_result = None
    if is_scale(scale.right_item):
        right_scale_result = balance_scale(scale.right_item, scales)
        right_mass += right_scale_result.total_weight
    
    # Calculate what masses need to be added to balance this scale
    difference = left_mass - right_mass
    if difference > 0:

        scale.right_added_mass = difference
        right_mass += difference
    elif difference < 0:
        scale.left_added_mass = -difference
        left_mass += (-difference)
    
    total_weight = 1 + left_mass + right_mass
    total_added_mass = scale.left_added_mass + scale.right_added_mass
    
    return WeightResult(total_weight, total_added_mass)

def main():
    
    scales = {}
    scale_order = []
    
    # Read input from stdin
    for line in sys.stdin:
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        
        parts = line.split(',')
        if len(parts) == 3:
            scale_name = parts[0].strip()
            left = parts[1].strip()
            right = parts[2].strip()
            
            scales[scale_name] = Scale(scale_name, left, right)
            scale_order.append(scale_name)

    child_scales = set()
    for scale in scales.values():
        if is_scale(scale.left_item):
            child_scales.add(scale.left_item)
        if is_scale(scale.right_item):
            child_scales.add(scale.right_item)
    
    root_scale = None
    for scale_name in scales.keys():
        if scale_name not in child_scales:
            root_scale = scale_name
            break
    
    # Balance the tree starting from root
    if root_scale:
        balance_scale(root_scale, scales)
    
    # Output results in alphabetical order
    scale_order.sort()
    for scale_name in scale_order:
        scale = scales[scale_name]
        print(f"{scale_name},{scale.left_added_mass},{scale.right_added_mass}")

if __name__ == "__main__":
    main()