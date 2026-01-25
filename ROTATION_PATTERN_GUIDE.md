# ROTATION PATTERN GUIDE
## Titan Quantum Brain v2 - Prompt Engineering Reference

**Date**: January 2026  
**Version**: 1.0

---

## 📖 OVERVIEW

The Rotational Fractal Brain uses a unique **rotation-based prompt engineering** system where different types of prompts trigger specific rotation patterns. These rotations change the brain's processing orientation, affecting which rooms process the input and how the data flows through the system.

This guide provides:
- Complete reference for all rotation patterns
- Best practices for prompt engineering
- API documentation for rotation control
- Troubleshooting common issues

---

## 🎯 ROTATION PATTERN REFERENCE

### Standard Patterns

| Prompt Keywords | Axis | Degrees | Effect |
|-----------------|------|---------|--------|
| **Analyze**, Review, Check | Z | 90° | In-plane rotation, systematic analysis |
| **Create**, Build, Make, Generate | X | 90° | Side view rotation, creative processing |
| **Find**, Search, Look, Query | Y | 90° | Front view rotation, focused search |
| **Transform**, Convert, Change | X+Y | 45° each | Combined rotation, transformation |
| **Explain**, Describe, Teach | Z | 30° | Gentle rotation, educational mode |
| **Default** (no match) | Random | 45° | Random axis, exploratory mode |

### Detailed Pattern Descriptions

#### 1. Analysis Mode (Z-axis, 90°)

**Keywords**: `analyze`, `review`, `check`, `examine`, `inspect`, `investigate`, `audit`

**Effect**:
- Rotates all floors 90° around the Z-axis
- Enables systematic, in-plane processing
- Ideal for code review, debugging, and systematic checks

**Use Cases**:
```
"Analyze the performance bottlenecks"
"Review the security implementation"
"Check for memory leaks"
"Examine the algorithm complexity"
```

**Brain State After**:
```
Layer Rotations: [90, 90, 90]
Axis Orientations: {'x': 0, 'y': 0, 'z': 90}
```

#### 2. Creation Mode (X-axis, 90°)

**Keywords**: `create`, `build`, `make`, `generate`, `develop`, `construct`, `implement`, `write`, `code`

**Effect**:
- Rotates all floors 90° around the X-axis
- Enables side-view, creative processing
- Ideal for code generation, feature development

**Use Cases**:
```
"Create a new authentication module"
"Build a REST API endpoint"
"Make the function faster"
"Generate unit tests"
```

**Brain State After**:
```
Layer Rotations: [90, 90, 90]
Axis Orientations: {'x': 90, 'y': 0, 'z': 0}
```

#### 3. Search Mode (Y-axis, 90°)

**Keywords**: `find`, `search`, `look`, `query`, `locate`, `discover`, `identify`, `detect`

**Effect**:
- Rotates all floors 90° around the Y-axis
- Enables front-view, focused processing
- Ideal for debugging, bug hunting, information retrieval

**Use Cases**:
```
"Find the off-by-one error"
"Search for the memory leak"
"Look at the boundary conditions"
"Detect the race condition"
```

**Brain State After**:
```
Layer Rotations: [90, 90, 90]
Axis Orientations: {'x': 0, 'y': 90, 'z': 0}
```

#### 4. Transformation Mode (X+Y, 45° each)

**Keywords**: `transform`, `convert`, `change`, `modify`, `refactor`, `rewrite`, `migrate`, `translate`

**Effect**:
- Rotates all floors 45° around X and Y axes
- Enables multi-perspective transformation
- Ideal for data conversion, refactoring, migration

**Use Cases**```
"Transform the data format"
"Convert JSON to XML"
"Change the database schema"
"Refactor for better performance"
```

**Brain State After**:
```
Layer Rotations: [90, 90, 90]
Axis Orientations: {'x': 45, 'y': 45, 'z': 0}
Total: 90° combined rotation
```

#### 5. Explanation Mode (Z-axis, 30°)

**Keywords**: `explain`, `describe`, `teach`, `document`, `illustrate`, `demonstrate`, `show`

**Effect**:
- Rotates all floors 30° around the Z-axis
- Gentle rotation for educational content
- Ideal for documentation, tutorials, explanations

**Use Cases**:
```
"Explain how the algorithm works"
"Describe the architecture"
"Teach me about quantum computing"
"Document the API endpoints"
```

**Brain State After**:
```
Layer Rotations: [30, 30, 30]
Axis Orientations: {'x': 0, 'y': 0, 'z': 30}
```

#### 6. Default Mode (Random, 45°)

**Keywords**: Any prompt not matching above patterns

**Effect**:
- Randomly selects an axis (X, Y, or Z)
- Rotates 45° around selected axis
- Exploratory processing mode

**Use Cases**:
```
"Process this data"  # No specific keywords
"Handle the request"  # Generic command
```

**Brain State After** (example):
```
Layer Rotations: [45, 45, 45]
Axis Orientations: {'x': 45, 'y': 0, 'z': 0}  # Random choice
```

---

## 🔧 MANUAL ROTATION CONTROL

### Rotation Engine API

```python
from Titan_Quantum_Brainv2_classes import RotationalFractalBrain

brain = RotationalFractalBrain(num_floors=3, rooms_per_floor=8)
engine = brain.engine
```

#### Rotate a Specific Layer

```python
# Rotate floor 0 around Z-axis by 90 degrees
engine.rotate_layer(0, 'z', 90)

# Rotate floor 2 around X-axis by 45 degrees
engine.rotate_layer(2, 'x', 45)
```

#### Rotate All Layers

```python
# Rotate all floors around Z-axis
engine.rotate_all_layers('z', 90)

# Rotate all floors around X-axis
engine.rotate_all_layers('x', 45)
```

#### Cycle Layers

```python
# Move floors up (top floor goes to bottom)
engine.cycle_layers('up')

# Move floors down (bottom floor goes to top)
engine.cycle_layers('down')
```

#### Rubik's Cube Moves

```python
# Rotate top face clockwise
engine.rubik_move('top', 'clockwise')

# Rotate front face counter-clockwise
engine.rubik_move('front', 'counter_clockwise')

# Available faces: 'top', 'bottom', 'front', 'back', 'left', 'right'
# Available directions: 'clockwise', 'counter_clockwise'
```

#### State Management

```python
# Get current rotation state
state = engine.get_rotation_state()
print(state['layer_rotations'])
print(state['axis_orientations'])
print(state['total_operations'])

# Set specific rotation state
target_state = {
    'layer_rotations': [90, 90, 90],
    'axis_orientations': {'x': 0, 'y': 0, 'z': 90},
    'total_operations': 3
}
engine.set_rotation_state(target_state)

# Reset to identity (no rotation)
engine.reset_rotations()
```

---

## 🎨 PROMPT ENGINEERING BEST PRACTICES

### 1. Use Specific Keywords

**Good**:
```
"Analyze the algorithm complexity"
"Create a new REST endpoint"
"Find the memory leak"
```

**Less Effective**:
```
"Look at the code" (ambiguous - use "Analyze" or "Find")
"Do something" (no keywords)
```

### 2. Match Pattern to Task

| Task Type | Recommended Pattern |
|-----------|---------------------|
| Code Review | Analysis Mode |
| Bug Fixing | Search Mode |
| New Features | Creation Mode |
| Refactoring | Transformation Mode |
| Documentation | Explanation Mode |

### 3. Combine Keywords for Emphasis

```python
# Strong analysis
"Analyze thoroughly the performance bottlenecks"

# Strong creation  
"Create immediately a new authentication module"

# Strong search
"Find quickly the root cause of the issue"
```

### 4. Avoid Mixed Signals

**Avoid**:
```
"Create and analyze the function"  # Conflicting patterns
```

**Better**:
```
# Two separate calls
brain.rotate_prompt("Create a new function")
# ... process ...
brain.rotate_prompt("Analyze the implementation")
```

### 5. Reset Between Different Tasks

```python
# Task 1: Analysis
brain.rotate_prompt("Analyze the current implementation")
# ... analysis processing ...
brain.reset_rotations()

# Task 2: Creation
brain.rotate_prompt("Create a new feature")
# ... creation processing ...
```

---

## 📊 ROTATION STATE INTERPRETATION

### Understanding Rotation Values

| Value Range | Interpretation |
|-------------|----------------|
| 0° | Neutral state, no rotation applied |
| 0-30° | Slight rotation, gentle processing |
| 30-60° | Moderate rotation, balanced processing |
| 60-90° | Significant rotation, focused processing |
| 90-180° | Heavy rotation, intensive processing |
| 180°+ | Full rotation cycle, reset may be needed |

### Axis Meanings

| Axis | Processing Perspective |
|------|------------------------|
| **Z-axis** | In-plane, systematic, top-down view |
| **X-axis** | Side view, creative, lateral thinking |
| **Y-axis** | Front view, focused, direct approach |

### Detecting Current Mode

```python
def detect_mode(brain):
    """Detect current processing mode from rotation state"""
    state = brain.get_rotation_state()
    axis_orients = state['axis_orientations']
    layer_rots = state['layer_rotations']
    
    # Check for dominant axis
    max_axis = max(axis_orients, key=lambda k: abs(axis_orients[k]))
    max_angle = abs(axis_orients[max_axis])
    
    if max_angle < 10:
        return "NEUTRAL"
    elif max_angle == 30:
        return "EXPLANATION"
    elif max_angle == 90:
        modes = {
            'z': 'ANALYSIS',
            'x': 'CREATION',
            'y': 'SEARCH'
        }
        return modes.get(max_axis, 'UNKNOWN')
    elif max_axis == 'z':
        return "ANALYSIS"
    elif max_axis == 'x':
        return "CREATION"
    elif max_axis == 'y':
        return "SEARCH"
    else:
        return "TRANSFORMATION"
```

---

## 🔍 TROUBLESHOOTING

### Common Issues

#### Issue 1: No Rotation Occurring

**Symptom**: `brain.get_rotation_state()` shows all zeros

**Cause**: Prompt not matching any keyword pattern

**Solution**:
```python
# Check if prompt has keywords
brain.rotate_prompt("Analyze this")  # Use explicit keyword
```

#### Issue 2: Wrong Rotation Pattern

**Symptom**: "Create" triggering Y-axis instead of X-axis

**Cause**: Keyword matching order (first match wins)

**Solution**:
```python
# Check prompt for multiple keywords
# "Create and find" → "Create" (X-axis) wins
# Reorder words if needed
brain.rotate_prompt("Find and create")  # Y-axis wins
```

#### Issue 3: Rotation Accumulation

**Symptom**: Rotations keep adding up

**Cause**: Not resetting between operations

**Solution**:
```python
# Reset before new operation
brain.reset_rotations()
brain.rotate_prompt("New task")
```

#### Issue 4: Output Shape Changed

**Symptom**: Output shape doesn't match input shape

**Cause**: Apply rotation incorrectly in forward pass

**Solution**:
```python
# Use apply_rotations parameter correctly
output = brain(input_tensor, apply_rotations=True)
```

### Debug Commands

```python
# 1. Check current state
print(brain.get_rotation_state())

# 2. Get room-level details
for floor in brain.skyscraper:
    for room in floor.rooms:
        print(room.get_rotation_info())

# 3. Visualize (requires rotational_visualization.py)
from rotational_visualization import RotationalVisualizer
viz = RotationalVisualizer(brain)
print(viz.ascii_representation())

# 4. Export state for analysis
state_export = viz.export_state_json()
```

---

## 📈 PERFORMANCE TIPS

### 1. Batch Similar Tasks

```python
# Process all analysis tasks together
for task in analysis_tasks:
    brain.rotate_prompt(f"Analyze {task}")
    process(task)
brain.reset_rotations()
```

### 2. Use Auto-Rotation Judiciously

- Auto-rotation adds processing overhead
- For high-throughput scenarios, consider manual rotation
- Pre-set rotation state for repeated patterns

### 3. Monitor Rotation State

```python
# Track total operations
state = brain.get_rotation_state()
if state['total_operations'] > 1000:
    brain.reset_rotations()  # Prevent excessive rotation
```

---

## 🔗 RELATED DOCUMENTATION

- `Titan_Quantum_Brainv2_classes.py` - Core implementation
- `TODO_ROTATIONAL_BRAIN.md` - Task tracking
- `RESUME_FIX_PLAN.md` - Completion roadmap
- `ROTATIONAL_EXAMPLES.py` - Comprehensive examples
- `test_rotation_mechanics.py` - Test suite

---

**Document Version**: 1.0  
**Last Updated**: January 2026  
**Maintained By**: Titan Quantum Brain System

