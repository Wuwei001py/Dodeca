#!/usr/bin/env python3
"""
ROTATIONAL VISUALIZATION MODULE
================================
Visualization tools for the Rotational Fractal Brain.

Features:
- ASCII art representation of skyscraper structure
- Rotation state heatmap plotting
- Rotation sequence animation support
- Floor-by-floor visualization
- Rubik's cube style move visualization

Author: Titan Quantum Brain System
"""

import torch
import numpy as np
from typing import Dict, List, Optional, Tuple
from datetime import datetime


class RotationalVisualizer:
    """
    Visualize rotation states of the Rotational Fractal Brain.
    
    Usage:
        from Titan_Quantum_Brainv2_classes import RotationalFractalBrain
        from rotational_visualization import RotationalVisualizer
        
        brain = RotationalFractalBrain(num_floors=3, rooms_per_floor=8)
        visualizer = RotationalVisualizer(brain)
        
        # ASCII representation
        print(visualizer.ascii_representation())
        
        # Heatmap (requires matplotlib)
        visualizer.plot_rotation_heatmap()
        
        # Animation of rotation sequence
        visualizer.animate_rotations()
    """
    
    def __init__(self, brain=None, save_dir: str = "./visualization_output"):
        """
        Initialize visualizer.
        
        Args:
            brain: RotationalFractalBrain instance (optional)
            save_dir: Directory to save visualizations
        """
        self.brain = brain
        self.save_dir = save_dir
        
        # Floor labels for ASCII art
        self.floor_labels = ["TOP", "MID", "BOT"]
        self.axis_symbols = {'x': '↔', 'y': '↕', 'z': '⟳'}
        
        # Color codes for terminal output
        self.colors = {
            'reset': '\033[0m',
            'red': '\033[91m',
            'green': '\033[92m',
            'yellow': '\033[93m',
            'blue': '\033[94m',
            'purple': '\033[95m',
            'cyan': '\033[96m',
            'white': '\033[97m',
            'bold': '\033[1m'
        }
        
    def set_brain(self, brain):
        """Set the brain to visualize"""
        self.brain = brain
        
    def ascii_representation(self, use_colors: bool = True) -> str:
        """
        Generate ASCII art of the skyscraper with rotation states.
        
        Args:
            use_colors: Whether to use ANSI color codes
            
        Returns:
            String containing ASCII representation
        """
        if self.brain is None:
            return "[ERROR] No brain set. Call set_brain() first."
            
        lines = []
        lines.append("\n" + "=" * 60)
        lines.append("ROTATIONAL FRACTAL BRAIN - SKYSCRAPER VIEW")
        lines.append("=" * 60)
        
        # Get rotation state
        rot_state = self.brain.get_rotation_state()
        layer_rots = rot_state['layer_rotations']
        total_ops = rot_state['total_operations']
        
        # Build floor-by-floor visualization
        num_floors = self.brain.num_floors
        rooms_per_floor = self.brain.rooms_per_floor
        
        # Grid size for room arrangement
        grid_size = int(np.ceil(np.sqrt(rooms_per_floor)))
        
        lines.append(f"\nTotal Floors: {num_floors}")
        lines.append(f"Rooms per Floor: {rooms_per_floor}")
        lines.append(f"Total Rooms: {num_floors * rooms_per_floor}")
        lines.append(f"Total Rotation Operations: {total_ops}")
        
        lines.append("\n" + "-" * 60)
        lines.append("FLOOR-BY-FLOOR VIEW (Top to Bottom)")
        lines.append("-" * 60)
        
        # Process each floor
        floors_data = []
        for floor_idx, floor in enumerate(self.brain.skyscraper):
            floor_info = floor.get_floor_info()
            floors_data.append(floor_info)
        
        # Display from top floor to bottom
        for floor_idx in range(num_floors - 1, -1, -1):
            floor_info = floors_data[floor_idx]
            level = floor_info['level']
            floor_rot = floor_info['floor_rotation']
            room_positions = floor_info['room_positions']
            
            # Floor header
            if use_colors:
                lines.append(f"\n{self.colors['bold']}{self.colors['cyan']}╔{'═' * 40}╗{self.colors['reset']}")
                lines.append(f"{self.colors['bold']}{self.colors['cyan']}║{self.colors['reset']} FLOOR {level} {self.colors['bold']}{self.colors['cyan']}".ljust(42) + f"║{self.colors['reset']}")
                lines.append(f"{self.colors['bold']}{self.colors['cyan']}╚{'═' * 40}╝{self.colors['reset']}")
            else:
                lines.append(f"\n╔{'═' * 40}╗")
                lines.append(f"║ FLOOR {level} {''.ljust(34)}║")
                lines.append(f"╚{'═' * 40}╝")
            
            # Room grid
            for row in range(grid_size):
                row_str = "  "
                for col in range(grid_size):
                    room_idx = row * grid_size + col
                    if room_idx < rooms_per_floor:
                        # Get room rotation info
                        room_info = floor_info['rooms'][room_idx]
                        room_id = room_info['room_id']
                        rot_matrix = np.array(room_info['rotation_matrix'])
                        
                        # Calculate total rotation magnitude
                        rot_mag = np.linalg.norm(rot_matrix - np.eye(3)) * 50
                        rot_mag = min(99, int(rot_mag))
                        
                        # Create room representation
                        if use_colors:
                            if rot_mag < 10:
                                room_str = f"[{room_id:2d}] "
                            elif rot_mag < 30:
                                room_str = f"{self.colors['yellow']}[{room_id:2d}]{self.colors['reset']} "
                            elif rot_mag < 60:
                                room_str = f"{self.colors['red']}[{room_id:2d}]{self.colors['reset']} "
                            else:
                                room_str = f"{self.colors['purple']}[{room_id:2d}]{self.colors['reset']} "
                        else:
                            room_str = f"[{room_id:2d}] "
                            
                        row_str += room_str
                    else:
                        row_str += "     "
                lines.append(row_str)
            
            # Floor rotation info
            rot_str = f"Floor Rotation: {floor_rot}°"
            lines.append(f"  {rot_str}")
            
            # Layer rotation from engine
            layer_rot = layer_rots[floor_idx] if floor_idx < len(layer_rots) else 0
            lines.append(f"  Layer Rotation: {layer_rot}°")
        
        # Legend
        lines.append("\n" + "-" * 60)
        lines.append("LEGEND (Room Rotation Intensity)")
        if use_colors:
            lines.append(f"  {self.colors['reset']}[  ] Normal rotation")
            lines.append(f"  {self.colors['yellow']}[  ] Moderate rotation{self.colors['reset']}")
            lines.append(f"  {self.colors['red']}[  ] High rotation{self.colors['reset']}")
            lines.append(f"  {self.colors['purple']}[  ] Extreme rotation{self.colors['reset']}")
        else:
            lines.append("  [  ] Normal rotation")
            lines.append("  [  ] Moderate rotation")
            lines.append("  [  ] High rotation")
            lines.append("  [  ] Extreme rotation")
        
        lines.append("-" * 60)
        
        # Rotation pattern reference
        lines.append("\nROTATION PATTERNS:")
        lines.append("  • 'Analyze', 'Review' → Z-axis (in-plane)")
        lines.append("  • 'Create', 'Build' → X-axis (side view)")
        lines.append("  • 'Find', 'Search' → Y-axis (front view)")
        lines.append("  • 'Transform' → X+Y combined")
        lines.append("  • 'Explain' → Gentle Z-axis")
        
        lines.append("\n" + "=" * 60)
        
        return "\n".join(lines)
    
    def ascii_quick_view(self) -> str:
        """
        Generate a compact ASCII view for quick inspection.
        
        Returns:
            Compact string representation
        """
        if self.brain is None:
            return "[ERROR] No brain set."
            
        rot_state = self.brain.get_rotation_state()
        layer_rots = rot_state['layer_rotations']
        total_ops = rot_state['total_operations']
        
        lines = []
        lines.append(f"\n🏢 ROTATIONAL SKYSCRAPER")
        lines.append(f"   Total Operations: {total_ops}")
        lines.append(f"   Layer Rotations: {layer_rots}")
        
        # Simple floor visualization
        for i in range(self.brain.num_floors - 1, -1, -1):
            rot = layer_rots[i] if i < len(layer_rots) else 0
            if abs(rot) < 10:
                emoji = "  "
            elif abs(rot) < 90:
                emoji = "↻ "
            elif abs(rot) < 180:
                emoji = "🌀 "
            else:
                emoji = "💫 "
            lines.append(f"   {emoji} Floor {i}: {rot:+4d}°")
        
        return "\n".join(lines)
    
    def plot_rotation_heatmap(self, save_path: Optional[str] = None, show_plot: bool = True):
        """
        Plot rotation state as a heatmap using matplotlib.
        
        Args:
            save_path: Path to save the figure (optional)
            show_plot: Whether to display the plot
            
        Returns:
            matplotlib figure or None if matplotlib not available
        """
        try:
            import matplotlib.pyplot as plt
            import matplotlib.patches as patches
        except ImportError:
            print("[WARNING] matplotlib not available. Using ASCII only.")
            return None
            
        if self.brain is None:
            print("[ERROR] No brain set.")
            return None
            
        fig, axes = plt.subplots(1, 2, figsize=(14, 6))
        
        # Left: Floor rotation heatmap
        ax1 = axes[0]
        rot_state = self.brain.get_rotation_state()
        layer_rots = rot_state['layer_rotations']
        
        # Create heatmap data
        num_floors = self.brain.num_floors
        rooms_per_floor = self.brain.rooms_per_floor
        
        # Floor rotation heatmap
        floor_data = np.zeros((num_floors, 1))
        for i in range(num_floors):
            floor_data[i, 0] = abs(layer_rots[i])
        
        im1 = ax1.imshow(floor_data, cmap='hot', aspect='auto', vmin=0, vmax=360)
        ax1.set_yticks(range(num_floors))
        ax1.set_yticklabels([f'Floor {i}' for i in range(num_floors)])
        ax1.set_xticks([])
        ax1.set_title('Floor Rotation Magnitude (°)', fontsize=12, fontweight='bold')
        plt.colorbar(im1, ax=ax1, label='Rotation (°)')
        
        # Add value annotations
        for i in range(num_floors):
            ax1.text(0, i, f'{layer_rots[i]:+d}°', ha='center', va='center', 
                    color='white' if floor_data[i, 0] > 180 else 'black', fontweight='bold')
        
        # Right: Room rotation per floor
        ax2 = axes[1]
        
        # Collect room rotation data
        room_data = []
        for floor in self.brain.skyscraper:
            floor_info = floor.get_floor_info()
            room_rots = []
            for room in floor_info['rooms']:
                rot_matrix = np.array(room['rotation_matrix'])
                rot_mag = np.linalg.norm(rot_matrix - np.eye(3)) * 180 / np.pi
                room_rots.append(rot_mag)
            
            # Pad to same length
            while len(room_rots) < rooms_per_floor:
                room_rots.append(0)
            room_data.append(room_rots[:rooms_per_floor])
        
        room_data = np.array(room_data)
        
        im2 = ax2.imshow(room_data, cmap='viridis', aspect='auto')
        ax2.set_yticks(range(num_floors))
        ax2.set_yticklabels([f'Floor {i}' for i in range(num_floors)])
        ax2.set_xticks(range(rooms_per_floor))
        ax2.set_xticklabels([f'R{i}' for i in range(rooms_per_floor)])
        ax2.set_title('Individual Room Rotation (°)', fontsize=12, fontweight='bold')
        plt.colorbar(im2, ax=ax2, label='Rotation (°)')
        
        plt.suptitle(f'Rotational Fractal Brain State\nTotal Operations: {rot_state["total_operations"]}', 
                    fontsize=14, fontweight='bold')
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=150, bbox_inches='tight')
            print(f"[SAVED] Heatmap to {save_path}")
        
        if show_plot:
            plt.show()
        
        return fig
    
    def plot_rotation_timeline(self, rotations: List[Dict], save_path: Optional[str] = None):
        """
        Plot timeline of rotation operations.
        
        Args:
            rotations: List of rotation states from get_rotation_state()
            save_path: Path to save the figure
            
        Returns:
            matplotlib figure or None
        """
        try:
            import matplotlib.pyplot as plt
        except ImportError:
            print("[WARNING] matplotlib not available.")
            return None
            
        if not rotations:
            print("[ERROR] No rotation data provided.")
            return None
            
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        
        # Extract data
        steps = list(range(len(rotations)))
        layer_rots_history = {i: [] for i in range(len(rotations[0]['layer_rotations']))}
        total_ops_history = []
        axis_rots_history = {'x': [], 'y': [], 'z': []}
        
        for state in rotations:
            total_ops_history.append(state['total_operations'])
            for i, rot in enumerate(state['layer_rotations']):
                layer_rots_history[i].append(rot)
            for axis, rot in state['axis_orientations'].items():
                axis_rots_history[axis].append(rot)
        
        # Plot 1: Layer rotations over time
        ax1 = axes[0, 0]
        for layer, rots in layer_rots_history.items():
            ax1.plot(steps, rots, label=f'Floor {layer}', linewidth=2)
        ax1.set_xlabel('Step')
        ax1.set_ylabel('Rotation (°)')
        ax1.set_title('Layer Rotations Over Time', fontweight='bold')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # Plot 2: Total operations
        ax2 = axes[0, 1]
        ax2.plot(steps, total_ops_history, 'g-', linewidth=2)
        ax2.fill_between(steps, total_ops_history, alpha=0.3)
        ax2.set_xlabel('Step')
        ax2.set_ylabel('Total Operations')
        ax2.set_title('Cumulative Rotation Operations', fontweight='bold')
        ax2.grid(True, alpha=0.3)
        
        # Plot 3: Axis orientations
        ax3 = axes[1, 0]
        colors = {'x': 'red', 'y': 'green', 'z': 'blue'}
        for axis, rots in axis_rots_history.items():
            ax3.plot(steps, rots, color=colors[axis], label=f'{axis}-axis', linewidth=2)
        ax3.set_xlabel('Step')
        ax3.set_ylabel('Rotation (°)')
        ax3.set_title('Axis Orientations Over Time', fontweight='bold')
        ax3.legend()
        ax3.grid(True, alpha=0.3)
        
        # Plot 4: Rotation rate (operations per step)
        ax4 = axes[1, 1]
        ops_rate = np.diff(total_ops_history)
        ax4.bar(steps[1:], ops_rate, color='purple', alpha=0.7)
        ax4.set_xlabel('Step')
        ax4.set_ylabel('New Operations')
        ax4.set_title('Rotation Operations per Step', fontweight='bold')
        ax4.grid(True, alpha=0.3)
        
        plt.suptitle('Rotation Sequence Analysis', fontsize=14, fontweight='bold')
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=150, bbox_inches='tight')
            print(f"[SAVED] Timeline to {save_path}")
        
        return fig
    
    def animate_rotations(self, rotation_sequence: List[Dict] = None, 
                          interval: int = 500, save_path: Optional[str] = None):
        """
        Create animation of rotation sequence.
        
        Args:
            rotation_sequence: List of rotation states (if None, uses brain state history)
            interval: Animation interval in milliseconds
            save_path: Path to save animation (gif format)
            
        Note: Requires matplotlib with animation support.
        """
        try:
            import matplotlib.pyplot as plt
            from matplotlib.animation import FuncAnimation, PillowWriter
        except ImportError:
            print("[WARNING] matplotlib animation not available.")
            return None
            
        if self.brain is None:
            print("[ERROR] No brain set.")
            return None
            
        if rotation_sequence is None:
            # Use current state only
            rotation_sequence = [self.brain.get_rotation_state()]
        
        if len(rotation_sequence) < 2:
            print("[WARNING] Need at least 2 states for animation.")
            return None
            
        # Setup figure
        fig, ax = plt.subplots(figsize=(10, 8))
        
        num_floors = self.brain.num_floors
        rooms_per_floor = self.brain.rooms_per_floor
        
        def update(frame):
            ax.clear()
            
            state = rotation_sequence[frame]
            layer_rots = state['layer_rotations']
            
            # Create bar chart of rotations
            bars = ax.barh(range(num_floors), [abs(r) for r in layer_rots], color='steelblue')
            
            # Add value labels
            for i, (bar, rot) in enumerate(zip(bars, layer_rots)):
                ax.text(bar.get_width() + 5, bar.get_y() + bar.get_height()/2, 
                       f'{rot:+d}°', va='center', fontweight='bold')
            
            ax.set_yticks(range(num_floors))
            ax.set_yticklabels([f'Floor {i}' for i in range(num_floors)])
            ax.set_xlabel('Rotation Magnitude (°)')
            ax.set_title(f'Rotation State - Step {frame}/{len(rotation_sequence)-1}\n'
                        f'Total Operations: {state["total_operations"]}', 
                        fontweight='bold')
            ax.set_xlim(0, max(abs(r) for s in rotation_sequence for r in s['layer_rotations']) * 1.3)
            ax.grid(True, alpha=0.3, axis='x')
        
        ani = FuncAnimation(fig, update, frames=len(rotation_sequence), 
                          interval=interval, repeat=True)
        
        if save_path:
            writer = PillowWriter(fps=1000/interval)
            ani.save(save_path, writer=writer)
            print(f"[SAVED] Animation to {save_path}")
        
        plt.close()
        
        return ani
    
    def export_state_json(self, filepath: str = None) -> Dict:
        """
        Export current rotation state to JSON-compatible dictionary.
        
        Args:
            filepath: Optional path to save JSON file
            
        Returns:
            State dictionary
        """
        if self.brain is None:
            print("[ERROR] No brain set.")
            return {}
            
        state = self.brain.get_rotation_state()
        
        # Add metadata
        export_data = {
            'timestamp': datetime.now().isoformat(),
            'num_floors': self.brain.num_floors,
            'rooms_per_floor': self.brain.rooms_per_floor,
            'total_rooms': self.brain.num_floors * self.brain.rooms_per_floor,
            'rotation_state': state
        }
        
        if filepath:
            import json
            with open(filepath, 'w') as f:
                json.dump(export_data, f, indent=2)
            print(f"[SAVED] State to {filepath}")
        
        return export_data
    
    def compare_states(self, states: List[Tuple[str, Dict]], save_path: Optional[str] = None):
        """
        Compare multiple rotation states side by side.
        
        Args:
            states: List of (name, state_dict) tuples
            save_path: Optional path to save comparison plot
        """
        try:
            import matplotlib.pyplot as plt
        except ImportError:
            print("[WARNING] matplotlib not available.")
            return
            
        num_states = len(states)
        num_floors = len(states[0][1]['layer_rotations']) if states else 0
        
        fig, axes = plt.subplots(1, num_states, figsize=(6*num_states, 5))
        if num_states == 1:
            axes = [axes]
        
        for ax, (name, state) in zip(axes, states):
            layer_rots = state['layer_rotations']
            
            bars = ax.barh(range(num_floors), [abs(r) for r in layer_rots], color='coral')
            
            for i, (bar, rot) in enumerate(zip(bars, layer_rots)):
                ax.text(bar.get_width() + 5, bar.get_y() + bar.get_height()/2, 
                       f'{rot:+d}°', va='center', fontweight='bold')
            
            ax.set_yticks(range(num_floors))
            ax.set_yticklabels([f'Floor {i}' for i in range(num_floors)])
            ax.set_xlabel('Rotation (°)')
            ax.set_title(name, fontweight='bold')
            ax.grid(True, alpha=0.3, axis='x')
        
        plt.suptitle('Rotation State Comparison', fontsize=14, fontweight='bold')
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=150, bbox_inches='tight')
            print(f"[SAVED] Comparison to {save_path}")
        
        plt.show()
        
        return fig
    
    def summary_report(self) -> str:
        """
        Generate a text summary of the current rotation state.
        
        Returns:
            Summary string
        """
        if self.brain is None:
            return "[ERROR] No brain set."
            
        state = self.brain.get_rotation_state()
        layer_rots = state['layer_rotations']
        axis_rots = state['axis_orientations']
        total_ops = state['total_operations']
        
        lines = []
        lines.append("\n" + "=" * 50)
        lines.append("ROTATIONAL BRAIN - STATE SUMMARY")
        lines.append("=" * 50)
        
        lines.append(f"\n📊 STATISTICS")
        lines.append(f"   Total Rotation Operations: {total_ops}")
        lines.append(f"   Floors: {self.brain.num_floors}")
        lines.append(f"   Rooms: {self.brain.num_floors * self.brain.rooms_per_floor}")
        
        lines.append(f"\n🔄 LAYER ROTATIONS")
        for i, rot in enumerate(layer_rots):
            direction = "↑" if rot > 0 else "↓" if rot < 0 else "○"
            lines.append(f"   Floor {i}: {rot:+4d}° {direction}")
        
        lines.append(f"\n🧭 AXIS ORIENTATIONS")
        for axis, rot in axis_rots.items():
            symbol = self.axis_symbols.get(axis, '?')
            lines.append(f"   {symbol} {axis}-axis: {rot:+4d}°")
        
        # Detect current mode based on rotations
        mode = self._detect_mode(layer_rots)
        lines.append(f"\n🎯 DETECTED MODE")
        lines.append(f"   {mode}")
        
        lines.append("\n" + "=" * 50)
        
        return "\n".join(lines)
    
    def _detect_mode(self, layer_rots: List[int]) -> str:
        """Detect the current processing mode based on rotation patterns"""
        total_rot = sum(abs(r) for r in layer_rots)
        
        if total_rot == 0:
            return "Neutral (No rotation applied)"
        
        # Check for specific patterns
        z_total = abs(layer_rots[-1]) if len(layer_rots) > 0 else 0
        x_total = sum(abs(r) for r in layer_rots[:len(layer_rots)//2])
        y_total = sum(abs(r) for r in layer_rots[len(layer_rots)//2:])
        
        if z_total > x_total and z_total > y_total:
            if z_total < 45:
                return "Analysis Mode (Gentle Z-rotation)"
            else:
                return "Review Mode (Z-axis rotation)"
        elif x_total > y_total and x_total > z_total:
            return "Creation Mode (X-axis rotation)"
        elif y_total > x_total and y_total > z_total:
            return "Search Mode (Y-axis rotation)"
        elif x_total > 0 and y_total > 0:
            return "Transformation Mode (X+Y combined rotation)"
        else:
            return "Mixed Rotation Mode"
    
    def demo(self):
        """Run demonstration of all visualization features"""
        print("\n" + "=" * 70)
        print("ROTATIONAL VISUALIZER - DEMONSTRATION")
        print("=" * 70)
        
        # Import and create brain
        from Titan_Quantum_Brainv2_classes import RotationalFractalBrain
        
        print("\n[1/5] Creating RotationalFractalBrain...")
        brain = RotationalFractalBrain(num_floors=3, rooms_per_floor=8)
        brain.eval()
        self.set_brain(brain)
        
        print("\n[2/5] Quick ASCII View:")
        print(self.ascii_quick_view())
        
        print("\n[3/5] Detailed ASCII Representation:")
        print(self.ascii_representation())
        
        print("\n[4/5] Summary Report:")
        print(self.summary_report())
        
        print("\n[5/5] Exporting state to JSON...")
        state_data = self.export_state_json()
        print(f"   Exported {len(state_data)} fields")
        
        print("\n" + "=" * 70)
        print("DEMONSTRATION COMPLETE")
        print("=" * 70)
        print("\nAdditional features available:")
        print("  • plot_rotation_heatmap() - Visual heatmap")
        print("  • plot_rotation_timeline() - Timeline analysis")
        print("  • animate_rotations() - Animation of rotation sequence")
        print("  • compare_states() - Compare multiple states")
        print("  • export_state_json() - Export to JSON file")
        print("=" * 70 + "\n")


# --- UTILITY FUNCTIONS ---

def visualize_skyscraper_ascii(floors: List[Dict], use_colors: bool = True) -> str:
    """
    Utility function to visualize skyscraper from floor data.
    
    Args:
        floors: List of floor dictionaries from SkyscraperFloor.get_floor_info()
        use_colors: Whether to use ANSI colors
        
    Returns:
        ASCII representation string
    """
    visualizer = RotationalVisualizer()
    return visualizer._floors_to_ascii(floors, use_colors)


def rotation_to_emoji(degrees: float) -> str:
    """
    Convert rotation magnitude to emoji.
    
    Args:
        degrees: Rotation angle
        
    Returns:
        Emoji representation
    """
    abs_deg = abs(degrees)
    
    if abs_deg < 10:
        return "○"
    elif abs_deg < 45:
        return "◔"
    elif abs_deg < 90:
        return "↻"
    elif abs_deg < 135:
        return "🌀"
    elif abs_deg < 180:
        return "⚙"
    elif abs_deg < 270:
        return "🌪"
    else:
        return "💫"


def format_rotation_state(state: Dict, compact: bool = False) -> str:
    """
    Format rotation state for display.
    
    Args:
        state: Rotation state dictionary
        compact: Use compact format
        
    Returns:
        Formatted string
    """
    if compact:
        rots = state.get('layer_rotations', [])
        total = state.get('total_operations', 0)
        return f"Layers: {rots}, Total: {total}"
    else:
        lines = []
        lines.append(f"Layer Rotations: {state.get('layer_rotations', [])}")
        lines.append(f"Axis Orientations: {state.get('axis_orientations', {})}")
        lines.append(f"Total Operations: {state.get('total_operations', 0)}")
        return "\n".join(lines)


# --- MAIN DEMO ---

if __name__ == "__main__":
    visualizer = RotationalVisualizer()
    visualizer.demo()

