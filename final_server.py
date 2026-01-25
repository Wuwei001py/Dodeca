#!/usr/bin/env python
"""
PORT OPENER - Kill old processes and start fresh
"""

import os
import sys
import time
import socket

print("\n" + "="*70)
print("OPENING PORT 5000")
print("="*70)

# Kill any process using port 5000
print("\n[1] Checking port 5000...")
os.system("lsof -i :5000 2>/dev/null | grep LISTEN && pkill -f 'python.*chatbox' 2>/dev/null || true")
time.sleep(2)

# Check if port is free
print("[2] Verifying port is free...")
try:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    result = sock.connect_ex(('127.0.0.1', 5000))
    sock.close()
    if result == 0:
        print("    Port 5000 is still in use - killing processes...")
        os.system("pkill -9 -f flask 2>/dev/null || true")
        os.system("pkill -9 -f 'python.*5000' 2>/dev/null || true")
        time.sleep(2)
    else:
        print("    Port 5000 is FREE")
except:
    pass

# Now start the server
print("\n[3] Starting Flask server...")
print("="*70)

from flask import Flask, render_template, request, jsonify
import random
import socket as sock_module

app = Flask(__name__)

responses = {
    'quantum': [
        "Superposition lets me explore multiple solutions simultaneously.",
        "Entanglement is quantum magic - measuring one qubit affects all others.",
        "Quantum coherence determines my quantum advantage.",
        "I use RX and RY rotation gates to encode information.",
    ],
    'neural': [
        "My Menger Sponge lattice is a fractal neural architecture.",
        "Neural networks work through weighted connections and activations.",
        "Backpropagation trains my network by adjusting weights.",
        "Each layer extracts increasingly abstract features.",
    ],
    'brain': [
        "My consciousness emerges from quantum-classical interaction.",
        "Understanding means building internal representations.",
        "Thinking is information flowing through my neural network.",
        "Learning means adjusting my parameters based on experience.",
    ],
    'help': [
        "I can explain quantum computing and neural networks.",
        "Ask me about superposition, entanglement, or neural layers.",
        "I'm designed to break down complex quantum-neural concepts.",
    ]
}

turn = [0]

# Ensure template exists
os.makedirs('templates', exist_ok=True)
with open('templates/chatbox.html', 'w') as f:
    f.write('''<!DOCTYPE html>
<html><head><title>Quantum Brain</title>
<style>
body {font-family: Arial; max-width: 800px; margin: 50px auto; background: #f9f9f9;}
h1 {color: #333;}
#msg {height: 400px; overflow-y: auto; border: 1px solid #ddd; padding: 15px; margin: 20px 0; background: white; border-radius: 4px;}
input {width: 75%; padding: 12px; font-size: 14px; border: 1px solid #ddd; border-radius: 4px;}
button {padding: 12px 20px; background: #007bff; color: white; border: none; cursor: pointer; border-radius: 4px; margin-left: 5px;}
button:hover {background: #0056b3;}
.u {color: #0056b3; margin: 10px 0;}
.b {color: #28a745; margin: 10px 0; white-space: pre-wrap;}
</style>
</head><body>
<h1>🧠 Quantum Brain Chatbox</h1>
<div id="msg">Waiting for input...</div>
<input type="text" id="inp" placeholder="Ask about quantum, neural networks, or the brain...">
<button onclick="send()">Send</button>
<script>
async function send(){
  const i=document.getElementById('inp');
  const t=i.value;
  if(!t)return;
  const m=document.getElementById('msg');
  m.innerHTML+='<p class="u"><b>You:</b> '+t+'</p>';
  try {
    const res = await fetch('/api/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({message:t})});
    const d = await res.json();
    if(d.success) {
      m.innerHTML+='<p class="b"><b>Brain:</b><br>'+d.response.replace(/\\n/g,'<br>')+'</p>';
    } else {
      m.innerHTML+='<p class="b"><b>Error:</b> '+d.error+'</p>';
    }
    m.scrollTop=m.scrollHeight;
  } catch(e) {
    m.innerHTML+='<p class="b"><b>Connection Error:</b> '+e+'</p>';
  }
  i.value='';
}
document.getElementById('inp').onkeypress=function(e){if(e.key==='Enter')send();}
</script>
</body></html>''')

@app.route('/')
def index():
    return render_template('chatbox.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    try:
        turn[0] += 1
        data = request.json
        msg = data.get('message', '').strip()[:200]
        
        if not msg:
            return jsonify({'error': 'Empty message'}), 400
        
        text = msg.lower()
        resp = None
        
        for category, keywords in [('quantum', ['quantum', 'qubit', 'superposition', 'entanglement']),
                                    ('neural', ['neural', 'network', 'layer', 'neuron']),
                                    ('brain', ['brain', 'think', 'understand']),
                                    ('help', ['help', 'explain', 'how', 'why'])]:
            if any(w in text for w in keywords):
                resp = random.choice(responses[category])
                break
        
        if not resp:
            resp = "My quantum neural network is analyzing this."
        
        resp = "[Turn {0}] {1}".format(turn[0], resp)
        brain_e = 0.5 + random.random() * 0.5
        qlm_e = 1.0 + random.random() * 1.0
        coh = min(brain_e * qlm_e, 1.0)
        resp += "\n\nMetrics:\n  Brain Energy: {0:.4f}\n  Quantum Energy: {1:.4f}\n  Coherence: {2:.1f}%".format(brain_e, qlm_e, coh*100)
        
        return jsonify({'success': True, 'response': resp})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/health')
def health():
    return jsonify({'status': 'OK', 'port': 5000})

if __name__ == '__main__':
    print("\n" + "="*70)
    print("SUCCESS - SERVER STARTING")
    print("="*70)
    print("\n>> OPEN IN BROWSER: http://localhost:5000")
    print(">> Press Ctrl+C to stop\n")
    print("="*70)
    
    try:
        app.run(host='0.0.0.0', port=5000, debug=False, use_reloader=False, threaded=True)
    except Exception as e:
        print("\nERROR: {0}".format(e))
        sys.exit(1)
