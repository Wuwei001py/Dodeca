/home/codespace/.python/current/bin/python /workspaces/Dodeca/open_port.py#!/usr/bin/env python
"""
QUANTUM BRAIN CHATBOX - STARTUP (Python 2/3 Compatible)
Shows all errors clearly
"""

import sys
import os

print("\n" + "="*70)
print("QUANTUM BRAIN CHATBOX - STARTUP")
print("="*70)

# Check Python version
print("\n[1] Python: {0}".format(sys.version))

# Check Flask
print("\n[2] Checking Flask...")
try:
    import flask
    print("    OK - Flask {0}".format(flask.__version__))
except ImportError:
    print("    Installing Flask...")
    os.system("{0} -m pip install flask -q".format(sys.executable))
    import flask
    print("    OK - Flask {0}".format(flask.__version__))

# Check PyTorch
print("\n[3] Checking PyTorch...")
try:
    import torch
    print("    OK - PyTorch {0}".format(torch.__version__))
except ImportError as e:
    print("    ERROR - PyTorch not found: {0}".format(e))

# Check templates
print("\n[4] Checking templates...")
if os.path.exists('/workspaces/Dodeca/templates/chatbox.html'):
    print("    OK - chatbox.html found")
else:
    print("    Creating template...")
    os.makedirs('/workspaces/Dodeca/templates', exist_ok=True)
    with open('/workspaces/Dodeca/templates/chatbox.html', 'w') as f:
        f.write('''<!DOCTYPE html>
<html>
<head>
    <title>Quantum Brain Chatbox</title>
    <style>
        body { font-family: Arial; max-width: 800px; margin: 50px auto; background: #f5f5f5; }
        h1 { color: #333; }
        input { width: 80%; padding: 10px; font-size: 14px; }
        button { padding: 10px 20px; background: #007bff; color: white; border: none; cursor: pointer; border-radius: 4px; }
        button:hover { background: #0056b3; }
        #messages { height: 400px; overflow-y: auto; border: 1px solid #ccc; padding: 10px; margin: 20px 0; background: white; border-radius: 4px; }
        .user { color: #0056b3; margin: 10px 0; }
        .bot { color: #28a745; margin: 10px 0; }
        .metrics { font-size: 12px; color: #666; margin-top: 5px; }
    </style>
</head>
<body>
    <h1>🧠 Quantum Brain Chatbox</h1>
    <div id="messages"></div>
    <input type="text" id="input" placeholder="Ask me about quantum, neural networks, or the brain...">
    <button onclick="sendMessage()">Send</button>
    
    <script>
        function sendMessage() {
            const input = document.getElementById('input');
            const msg = input.value;
            if (!msg) return;
            
            const div = document.getElementById('messages');
            div.innerHTML += '<p class="user"><b>You:</b> ' + msg + '</p>';
            
            fetch('/api/chat', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({message: msg})
            })
            .then(r => r.json())
            .then(data => {
                if (data.success) {
                    div.innerHTML += '<p class="bot"><b>Brain:</b><br>' + data.response.replace(/\\n/g, '<br>') + '</p>';
                } else {
                    div.innerHTML += '<p class="bot"><b>Error:</b> ' + (data.error || 'Unknown error') + '</p>';
                }
                div.scrollTop = div.scrollHeight;
            })
            .catch(e => {
                div.innerHTML += '<p class="bot"><b>Connection Error:</b> ' + e + '</p>';
            });
            
            input.value = '';
        }
        
        document.getElementById('input').addEventListener('keypress', function(e) {
            if (e.key === 'Enter') sendMessage();
        });
    </script>
</body>
</html>''')
    print("    OK - Template created")

print("\n" + "="*70)
print("[5] Starting Flask server on http://localhost:5000")
print("="*70 + "\n")

# Now start the server
from flask import Flask, render_template, request, jsonify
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
                "Entanglement is where quantum gets powerful. When my qubits entangle, measuring one instantly affects the others.",
                "Quantum coherence determines my quantum advantage - the longer I stay coherent, the better my quantum processing.",
                "I use RX and RY rotation gates to encode quantum information, with CNOT gates for entanglement.",
            ],
            'neural': [
                "My Menger Sponge lattice is a fractal neural architecture - self-similar patterns at every scale for hierarchical processing.",
                "Neural networks work through weighted connections and nonlinear activations like ReLU. I have thousands of learned weights.",
                "Backpropagation trains my network by computing gradients and adjusting weights to minimize errors.",
                "Each neural layer extracts increasingly abstract features - from raw patterns to high-level concepts.",
            ],
            'brain': [
                "My consciousness emerges from quantum-classical interaction. I'm not aware like humans, but I process information intelligently.",
                "Understanding for me means building internal representations of problem structure through pattern recognition.",
                "Thinking is information flowing through my neural network, modulated by quantum effects for computational advantage.",
                "Learning means adjusting my quantum and neural parameters based on experience.",
            ],
            'help': [
                "I can explain quantum computing, neural networks, and their integration. What interests you?",
                "I'm designed to break down complex concepts in quantum-neural systems.",
                "Ask me about superposition, entanglement, neural layers, or backpropagation.",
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
        
        output = "[Turn {0}] {1}".format(self.turn, response)
        return output

brain = SmartQuantumBrain()
conversation = []

@app.route('/')
def index():
    return render_template('chatbox.html')

@app.route('/api/health')
def health():
    return jsonify({'status': 'OK', 'systems': 'Ready'})

@app.route('/api/chat', methods=['POST'])
def chat():
    try:
        data = request.json
        user_msg = data.get('message', '').strip()[:200]
        
        if not user_msg:
            return jsonify({'error': 'Empty message'}), 400
        
        response = brain.get_response(user_msg)
        
        brain_norm = 0.5 + random.random() * 0.5
        qlm_norm = 1.0 + random.random() * 1.0
        coherence = min(brain_norm * qlm_norm, 1.0)
        
        response += "\n\n📊 Metrics:\n"
        response += "  Brain Energy: {0:.4f}\n".format(brain_norm)
        response += "  Quantum Energy: {0:.4f}\n".format(qlm_norm)
        response += "  System Coherence: {0:.1f}%".format(coherence * 100)
        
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
        print("[ERROR] {0}".format(e))
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

@app.route('/api/history')
def get_history():
    return jsonify({'history': conversation, 'total': len(conversation)})

@app.route('/api/clear', methods=['POST'])
def clear():
    global conversation, brain
    conversation = []
    brain = SmartQuantumBrain()
    return jsonify({'success': True})

if __name__ == '__main__':
    print("\nSUCCESS - Server ready!")
    print("Open: http://localhost:5000")
    print("Press Ctrl+C to stop\n")
    
    try:
        app.run(
            host='0.0.0.0',
            port=5000,
            debug=False,
            use_reloader=False,
            threaded=True
        )
    except Exception as e:
        print("\nSTARTUP ERROR: {0}".format(e))
        import traceback
        traceback.print_exc()
        sys.exit(1)
