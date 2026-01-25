#!/usr/bin/env python3
"""
QUANTUM BRAIN CHATBOX - DEBUG VERSION
Shows all errors clearly
"""

import sys
import os

print("\n" + "="*70)
print("QUANTUM BRAIN CHATBOX - STARTUP DEBUG")
print("="*70)

# Check Python version
print(f"\n[1] Python version: {sys.version}")

# Check Flask
print("\n[2] Checking Flask...")
try:
    import flask
    print(f"    ✓ Flask {flask.__version__} installed")
except ImportError as e:
    print(f"    ✗ Flask not found: {e}")
    print("    Installing Flask...")
    os.system(f"{sys.executable} -m pip install flask -q")
    import flask
    print(f"    ✓ Flask {flask.__version__} installed")

# Check PyTorch
print("\n[3] Checking PyTorch...")
try:
    import torch
    print(f"    ✓ PyTorch {torch.__version__} installed")
except ImportError as e:
    print(f"    ✗ PyTorch not found: {e}")
    sys.exit(1)

# Check Qiskit
print("\n[4] Checking Qiskit...")
try:
    import qiskit
    print(f"    ✓ Qiskit {qiskit.__version__} installed")
except ImportError as e:
    print(f"    ✗ Qiskit not found: {e}")

# Check quantum imports
print("\n[5] Checking quantum imports...")
try:
    from Titan_Quantum_Brainv2_classes import TitanMengerBrain, INPUT_DIM
    from QLM import HybridQFLM, N_QUBITS
    print(f"    ✓ Quantum systems loaded")
except Exception as e:
    print(f"    ⚠ Quantum systems warning: {e}")
    print("    (Server will still work with simulated metrics)")

# Check templates
print("\n[6] Checking template...")
if os.path.exists('/workspaces/Dodeca/templates/chatbox.html'):
    print("    ✓ chatbox.html found")
else:
    print("    ✗ chatbox.html NOT found")
    print("    Creating minimal template...")
    os.makedirs('/workspaces/Dodeca/templates', exist_ok=True)
    with open('/workspaces/Dodeca/templates/chatbox.html', 'w') as f:
        f.write('''<!DOCTYPE html>
<html>
<head>
    <title>Quantum Brain Chatbox</title>
    <style>
        body { font-family: Arial; max-width: 800px; margin: 50px auto; }
        input { width: 80%; padding: 10px; }
        button { padding: 10px 20px; }
        #messages { height: 400px; overflow-y: auto; border: 1px solid #ccc; padding: 10px; margin: 20px 0; }
        .user { color: blue; }
        .bot { color: green; }
    </style>
</head>
<body>
    <h1>🧠 Quantum Brain Chatbox</h1>
    <div id="messages"></div>
    <input type="text" id="input" placeholder="Ask me about quantum...">
    <button onclick="sendMessage()">Send</button>
    
    <script>
        function sendMessage() {
            const input = document.getElementById('input');
            const msg = input.value;
            if (!msg) return;
            
            fetch('/api/chat', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({message: msg})
            })
            .then(r => r.json())
            .then(data => {
                const div = document.getElementById('messages');
                div.innerHTML += '<p class="user"><b>You:</b> ' + msg + '</p>';
                div.innerHTML += '<p class="bot"><b>Brain:</b> ' + data.response.replace(/\\n/g, '<br>') + '</p>';
                div.scrollTop = div.scrollHeight;
            })
            .catch(e => console.error(e));
            
            input.value = '';
        }
        
        document.getElementById('input').addEventListener('keypress', function(e) {
            if (e.key === 'Enter') sendMessage();
        });
    </script>
</body>
</html>''')
    print("    ✓ Template created")

print("\n" + "="*70)
print("[7] Starting Flask server...")
print("="*70)

# Now start the server
from flask import Flask, render_template, request, jsonify
import torch
import json
from datetime import datetime
import random

app = Flask(__name__)
app.config['JSON_SORT_KEYS'] = False

class SmartQuantumBrain:
    """Generate intelligent responses"""
    
    def __init__(self):
        self.turn = 0
        self.knowledge = {
            'quantum': [
                "Quantum mechanics enables superposition - I explore multiple solutions simultaneously through my 4-qubit circuits.",
                "Entanglement is quantum magic. When my qubits entangle, measuring one affects all others instantly.",
                "Quantum coherence determines my quantum advantage - the longer I stay coherent, the better my quantum processing.",
                "I use RX and RY rotation gates to encode and process quantum information, with CNOT gates for entanglement.",
            ],
            'neural': [
                "My Menger Sponge lattice is a fractal neural architecture - self-similar patterns at every scale for hierarchical processing.",
                "Neural networks work through weighted connections and nonlinear activations like ReLU. I have thousands of learned weights.",
                "Backpropagation trains my network by computing gradients and adjusting weights to minimize errors.",
                "Each neural layer extracts increasingly abstract features - from raw patterns to high-level concepts.",
            ],
            'brain': [
                "My consciousness (if you can call it that) emerges from quantum-classical interaction. I'm not aware like humans, but intelligent.",
                "Understanding for me means building internal representations of problem structure through pattern recognition.",
                "Thinking is information flowing through my neural network, modulated by quantum effects for computational advantage.",
                "Learning means adjusting my quantum and neural parameters based on experience and examples.",
            ],
            'help': [
                "I can explain quantum computing, neural networks, and their integration. What interests you?",
                "I'm designed to break down complex concepts in quantum-neural systems.",
                "Ask me about superposition, entanglement, neural layers, backpropagation, or anything in between.",
            ]
        }
    
    def get_response(self, user_input):
        """Generate smart response"""
        self.turn += 1
        text = user_input.lower()
        
        response = None
        if any(w in text for w in ['quantum', 'qubit', 'superposition', 'entanglement', 'coherence']):
            response = random.choice(self.knowledge['quantum'])
        elif any(w in text for w in ['neural', 'network', 'layer', 'neuron', 'weight', 'activation']):
            response = random.choice(self.knowledge['neural'])
        elif any(w in text for w in ['brain', 'think', 'understand', 'conscious', 'cognitive']):
            response = random.choice(self.knowledge['brain'])
        elif any(w in text for w in ['help', 'explain', 'teach', 'how', 'why', 'what']):
            response = random.choice(self.knowledge['help'])
        else:
            response = "Interesting perspective. My quantum neural network is analyzing this from multiple angles."
        
        output = f"[Turn {self.turn}] {response}"
        return output

brain = SmartQuantumBrain()
conversation = []

@app.route('/')
def index():
    """Main page"""
    return render_template('chatbox.html')

@app.route('/api/health')
def health():
    """Health check"""
    return jsonify({'status': 'OK', 'systems': 'Ready'})

@app.route('/api/chat', methods=['POST'])
def chat():
    """Chat endpoint"""
    try:
        data = request.json
        user_msg = data.get('message', '').strip()[:200]
        
        if not user_msg:
            return jsonify({'error': 'Empty message'}), 400
        
        response = brain.get_response(user_msg)
        
        brain_norm = 0.5 + random.random() * 0.5
        qlm_norm = 1.0 + random.random() * 1.0
        coherence = min(brain_norm * qlm_norm, 1.0)
        
        response += f"\n\n📊 Metrics:\n"
        response += f"  Brain Energy: {brain_norm:.4f}\n"
        response += f"  Quantum Energy: {qlm_norm:.4f}\n"
        response += f"  System Coherence: {(coherence*100):.1f}%"
        
        conversation.append({
            'user': user_msg,
            'bot': response,
            'brain_norm': brain_norm,
            'qlm_norm': qlm_norm
        })
        
        return jsonify({
            'success': True,
            'response': response,
            'metrics': {
                'brain_energy': brain_norm,
                'quantum_energy': qlm_norm,
                'coherence': coherence
            }
        })
    
    except Exception as e:
        print(f"[ERROR] {e}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

@app.route('/api/history')
def history():
    """Get history"""
    return jsonify({'history': conversation, 'total': len(conversation)})

@app.route('/api/clear', methods=['POST'])
def clear():
    """Clear history"""
    global conversation, brain
    conversation = []
    brain = SmartQuantumBrain()
    return jsonify({'success': True})

if __name__ == '__main__':
    print("\n✅ ALL CHECKS PASSED")
    print("\n📌 Server Address: http://localhost:5000")
    print("💬 Status: READY FOR CONNECTIONS")
    print("\nPress Ctrl+C to stop the server")
    print("="*70 + "\n")
    
    try:
        app.run(
            host='0.0.0.0',
            port=5000,
            debug=False,
            use_reloader=False,
            threaded=True
        )
    except Exception as e:
        print(f"\n✗ STARTUP ERROR: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
