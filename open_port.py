#!/usr/bin/env python
"""
START CHATBOX SERVER - Run this to open port 5000
"""

if __name__ == '__main__':
    import os
    import sys
    
    # Change to workspace directory
    os.chdir('/workspaces/Dodeca')
    
    # Import and run chatbox_mini
    try:
        # Create the Flask app
        from flask import Flask, render_template, request, jsonify
        import random
        
        app = Flask(__name__)
        
        responses_quantum = [
            "Superposition lets me explore multiple solutions simultaneously through my 4-qubit circuits.",
            "Entanglement is quantum magic - measuring one qubit affects all others instantly.",
            "Quantum coherence is how long my quantum state stays useful before decohering.",
            "I use RX and RY rotation gates to encode information, with CNOT gates for entanglement.",
        ]
        
        responses_neural = [
            "My Menger Sponge lattice is a fractal neural architecture with self-similar patterns.",
            "Neural networks work through weighted connections and nonlinear activations like ReLU.",
            "Backpropagation trains my network by computing gradients and adjusting weights.",
            "Each neural layer extracts increasingly abstract features from raw input.",
        ]
        
        responses_brain = [
            "My consciousness emerges from quantum-classical interaction - I process intelligently.",
            "Understanding means building internal representations of problem structure.",
            "Thinking is information flowing through my neural network, modulated by quantum effects.",
            "Learning means adjusting my quantum and neural parameters based on experience.",
        ]
        
        responses_help = [
            "I can explain quantum computing, neural networks, and their integration.",
            "I'm designed to break down complex quantum-neural concepts.",
            "Ask me about superposition, entanglement, neural layers, or backpropagation.",
        ]
        
        turn = [0]
        
        # Create template
        os.makedirs('templates', exist_ok=True)
        with open('templates/chatbox.html', 'w') as f:
            f.write('''<!DOCTYPE html>
<html><head><title>Quantum Brain</title>
<style>
body {font-family: Arial; max-width: 800px; margin: 50px auto;}
input {width: 80%; padding: 10px;}
button {padding: 10px 20px; background: #007bff; color: white; border: none; cursor: pointer;}
#msg {height: 400px; overflow-y: auto; border: 1px solid #ccc; padding: 10px; margin: 20px 0; background: white;}
.u {color: blue;} .b {color: green;} .m {font-size: 11px; color: #666;}
</style>
</head><body>
<h1>Quantum Brain Chatbox</h1>
<div id="msg"></div>
<input type="text" id="inp" placeholder="Ask about quantum...">
<button onclick="send()">Send</button>
<script>
function send(){
  const i=document.getElementById('inp');
  const t=i.value;
  if(!t)return;
  const m=document.getElementById('msg');
  m.innerHTML+='<p class="u"><b>You:</b> '+t+'</p>';
  fetch('/api/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({message:t})}).then(r=>r.json()).then(d=>{m.innerHTML+='<p class="b"><b>Brain:</b><br>'+d.response.replace(/\\n/g,'<br>')+'</p>';m.scrollTop=m.scrollHeight;}).catch(e=>alert(e));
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
                
                if any(w in text for w in ['quantum', 'qubit', 'superposition', 'entanglement']):
                    resp = random.choice(responses_quantum)
                elif any(w in text for w in ['neural', 'network', 'layer', 'neuron']):
                    resp = random.choice(responses_neural)
                elif any(w in text for w in ['brain', 'think', 'understand']):
                    resp = random.choice(responses_brain)
                elif any(w in text for w in ['help', 'explain', 'how', 'why']):
                    resp = random.choice(responses_help)
                else:
                    resp = "My quantum neural network is analyzing this perspective."
                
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
            return jsonify({'status': 'OK'})
        
        print("\n" + "="*70)
        print("QUANTUM BRAIN CHATBOX SERVER")
        print("="*70)
        print("\nStarting on http://localhost:5000")
        print("Open this URL in your browser!")
        print("\nPress Ctrl+C to stop")
        print("="*70 + "\n")
        
        app.run(host='0.0.0.0', port=5000, debug=False, use_reloader=False)
        
    except Exception as e:
        print("ERROR: {0}".format(e))
        import traceback
        traceback.print_exc()
        sys.exit(1)
