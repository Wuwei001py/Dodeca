import gradio as gr
import numpy as np
import random
import copy
import time

# --- 1. THE QUANTUM ENGINE (IBM QISKIT) ---
# This ensures true unpredictability in how they learn
try:
    from qiskit import QuantumCircuit
    from qiskit_aer import AerSimulator
    QUANTUM_AVAILABLE = True
    print("STATUS: IBM QUANTUM LIBRARIES DETECTED.")
except ImportError:
    QUANTUM_AVAILABLE = False
    print("STATUS: QUANTUM LIBRARIES MISSING. FALLING BACK TO STANDARD MATH.")

class QuantumSoul:
    def __init__(self):
        if QUANTUM_AVAILABLE:
            self.sim = AerSimulator()
    
    def consult_the_void(self):
        """
        Decides: Do I follow the rules (0) or break them (1)?
        """
        if not QUANTUM_AVAILABLE:
            return random.randint(0, 1)

        # 1. Initialize Qubit
        qc = QuantumCircuit(1, 1)
        # 2. Put into Superposition (Hadamard Gate)
        qc.h(0) 
        # 3. Measure
        qc.measure(0, 0)
        
        # 4. Execute
        result = self.sim.run(qc, shots=1, memory=True).result()
        return int(result.get_memory()[0])

# --- 2. THE BRAIN (Neural Net) ---
def tanh(x): return np.tanh(x)

class TitanBrain:
    def __init__(self):
        self.W1 = np.random.randn(8, 16) * 0.2
        self.W2 = np.random.randn(16, 4) * 0.2

    def reflex(self, sensors):
        h = np.maximum(0, np.dot(sensors, self.W1))
        out = tanh(np.dot(h, self.W2))
        return out

    def mimic(self, teacher_brain, innovation_level):
        # COPYING THE MASTER
        # Innovation Level comes from the Quantum Soul
        noise_factor = 0.01 if innovation_level == 0 else 0.2
        
        self.W1 = teacher_brain.W1 + (np.random.randn(8, 16) * noise_factor)
        self.W2 = teacher_brain.W2 + (np.random.randn(16, 4) * noise_factor)

# --- 3. THE UNIT (The Child) ---
class TitanUnit:
    def __init__(self, name):
        self.name = name
        self.brain = TitanBrain()
        self.soul = QuantumSoul() # Each Titan has its own Qubit
        
        self.tilt = 0.0
        self.temp = 37.0
        self.status = "INIT"
        self.score = 0
        self.quantum_state = "FLUX"

    def reset(self):
        self.tilt = 0.0
        self.temp = 37.0
        self.status = "REBOOT"

# --- 4. THE PLAYGROUND (Physics) ---
class Playground:
    def __init__(self):
        self.squad = [
            TitanUnit("GOLD"), TitanUnit("SILVER"),
            TitanUnit("RED"),  TitanUnit("BLUE"),
            TitanUnit("GREEN")
        ]
        self.physics_timer = 0

    def run_cycle(self, obstacle_mode):
        self.physics_timer += 0.1
        
        # GENERATE FORCE (The Wind/Gravity)
        force = 0.0
        if obstacle_mode == "THE BEAM": force = np.sin(self.physics_timer) * 0.2
        elif obstacle_mode == "THE SWING": force = np.cos(self.physics_timer * 2) * 0.8
        elif obstacle_mode == "THE SPINNER": force = 0.5 + (np.sin(self.physics_timer) * 0.1)

        best_score = -9999
        sensei = None
        report = []

        for unit in self.squad:
            # 1. QUANTUM DECISION
            # Every cycle, they check their soul.
            # 0 = LOGIC (Stable, Low Heat)
            # 1 = CHAOS (Risky, High Heat, Fast Learning)
            q_bit = unit.soul.consult_the_void()
            unit.quantum_state = "LOGIC" if q_bit == 0 else "CHAOS"
            
            # 2. PHYSICS
            if unit.temp > 1000.0: unit.reset()
            
            unit.tilt += force + np.random.normal(0, 0.05)
            
            sensors = np.array([unit.tilt, unit.temp/1000, force, 1, 0, 0, 0, 0])
            correction = unit.brain.reflex(sensors)[0] * 1.5
            
            unit.tilt += correction
            
            # 3. THERMODYNAMICS (Affected by Quantum State)
            # Chaos Mode generates more heat but allows faster movement
            heat_mult = 1.5 if q_bit == 1 else 1.0
            
            effort = abs(correction)
            unit.temp += (effort * 5.0 * heat_mult) - 2.0
            unit.temp = max(37.0, unit.temp)

            unit.score += (1.0 - abs(unit.tilt))
            
            if unit.score > best_score:
                best_score = unit.score
                sensei = unit

            # Formatting
            icon = "⚛️" if q_bit == 1 else "📐"
            bar = "█" * int(min(10, unit.temp / 100))
            report.append(f"{icon} {unit.name}: Tilt {unit.tilt:.2f} | {int(unit.temp)}°C [{bar}] | {unit.status}")

        # 4. SOCIAL LEARNING
        for unit in self.squad:
            if abs(unit.tilt) > 1.5 and sensei != unit:
                # If Chaos Mode (1), they try a risky mutation
                # If Logic Mode (0), they copy the Sensei perfectly
                q_val = 1 if unit.quantum_state == "CHAOS" else 0
                unit.brain.mimic(sensei.brain, q_val)
                unit.status = f"LEARNING via {unit.quantum_state}"
                unit.tilt *= 0.5

        return "\n".join(report), sensei.name

# --- 5. UI ---
gym = Playground()

def play_loop(obstacle):
    log, leader = gym.run_cycle(obstacle)
    return log, f"🏆 SENSEI: {leader}"

theme = gr.themes.Soft(primary_hue="purple", secondary_hue="zinc").set(
    body_background_fill="#000000", body_text_color="#00FF00"
)

with gr.Blocks(theme=theme, title="QUANTUM PLAYGROUND") as app:
    gr.Markdown("# ⚛️ TITAN QUANTUM TRAINING")
    gr.Markdown("Using IBM Qiskit to drive Evolutionary Decisions.")
    
    with gr.Row():
        obst = gr.Radio(["THE BEAM", "THE SWING", "THE SPINNER"], label="Obstacle", value="THE BEAM")
        leader = gr.Textbox(label="Current Leader")
    
    output = gr.Textbox(label="Live Quantum Telemetry", lines=10)
    
    timer = gr.Timer(0.3)
    timer.tick(play_loop, inputs=[obst], outputs=[output, leader])

if __name__ == "__main__":
    app.launch()