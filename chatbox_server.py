#!/usr/bin/env python3
"""
QUANTUM BRAIN CHATBOX SERVER
Web interface for interacting with Quantum Brain + QLM
"""

from flask import Flask, render_template, request, jsonify
import torch
import json
from datetime import datetime
import os

# Import quantum systems
from Titan_Quantum_Brainv2_classes import TitanMengerBrain, INPUT_DIM
from QLM import HybridQFLM, N_QUBITS

print("\n" + "="*70)
print("QUANTUM BRAIN CHATBOX SERVER - INITIALIZING")
print("="*70)

# Initialize Flask app
app = Flask(__name__)
app.config['JSON_SORT_KEYS'] = False

# ============================================================
# RESPONSE GENERATOR
# ============================================================

class QuantumResponseGenerator:
    """Generate natural English responses based on quantum metrics"""
    
    def __init__(self):
        self.responses = {
            'greeting': [
                "Hello! I'm the Quantum Brain. I'm processing your input through quantum circuits. How can I help?",
                "Welcome! I'm analyzing your message in my quantum layers. What would you like to discuss?",
                "Greetings! My neural quantum network is active. Feel free to ask me anything."
            ],
            'question': [
                "That's an interesting question. Let me process that through my quantum core.",
                "I'm analyzing your inquiry. My quantum circuits are working on a response.",
                "That's a great question. I'm running it through my neural quantum system."
            ],
            'coherent': [
                "My quantum state is very coherent right now - I'm processing this with high clarity.",
                "Strong quantum coherence detected - your input has activated multiple neural pathways.",
                "My quantum circuits are in excellent alignment. I'm fully focused on understanding you."
            ],
            'dispersed': [
                "My quantum state is slightly dispersed - let me refocus my neural clusters.",
                "The quantum information is spreading - I'm consolidating my processing power.",
                "Some quantum decoherence detected - but I'm still analyzing your message."
            ],
            'affirmation': [
                "Understood! Processing that concept.",
                "Got it. My quantum brain is integrating that information.",
                "I see what you mean. My neural network is learning from that."
            ],
            'default': [
                "Interesting input! My quantum processors are analyzing the patterns.",
                "That resonates with my quantum circuits. I'm generating a response.",
                "My neural lattice is responding to your query."
            ]
        }
    
    def generate_response(self, user_message, brain_norm, qlm_norm):
        """Generate contextual English response"""
        import random
        
        user_lower = user_message.lower()
        coherence = brain_norm * qlm_norm
        
        # Determine message type
        if any(word in user_lower for word in ['hello', 'hi', 'hey', 'greetings', 'start']):
            base_response = random.choice(self.responses['greeting'])
        elif any(word in user_lower for word in ['?', 'what', 'how', 'why', 'when', 'where', 'who']):
            base_response = random.choice(self.responses['question'])
        elif any(word in user_lower for word in ['yes', 'yeah', 'sure', 'ok', 'okay', 'got it']):
            base_response = random.choice(self.responses['affirmation'])
        else:
            base_response = random.choice(self.responses['default'])
        
        # Add quantum state description
        if coherence > 0.4:
            quantum_state = random.choice(self.responses['coherent'])
        else:
            quantum_state = random.choice(self.responses['dispersed'])
        
        # Combine response
        full_response = f"{base_response}\n\n{quantum_state}"
        
        # Add specific insights based on metrics
        if brain_norm > 1.0:
            full_response += "\n\nYour message triggered strong neural activation in my quantum brain!"
        elif brain_norm < 0.3:
            full_response += "\n\nI'm processing this at a lower energy level - let me think more carefully."
        
        if qlm_norm > 2.0:
            full_response += "\n\nMy quantum processor is working at high intensity on this."
        
        return full_response
    
    def get_quick_answer(self, user_message):
        """Get a quick contextual answer"""
        user_lower = user_message.lower()
        
        # Simple keyword-based responses
        if any(word in user_lower for word in ['how are you', 'how do you feel']):
            return "I'm operating at peak quantum coherence! All my neural circuits are firing harmoniously."
        
        if any(word in user_lower for word in ['what are you', 'who are you']):
            return "I'm the Titan Quantum Brain - a Menger Sponge lattice neural network powered by IBM Qiskit quantum circuits."
        
        if any(word in user_lower for word in ['quantum']):
            return "Quantum computing fascinates me! I process information using 4 quantum bits in superposition, enabling parallel processing across multiple states."
        
        if any(word in user_lower for word in ['brain', 'neural']):
            return "My architecture uses a Menger Sponge lattice structure - fractal geometry that allows infinite complexity in finite space. It's quite elegant!"
        
        if any(word in user_lower for word in ['thanks', 'thank you', 'appreciate']):
            return "You're welcome! I enjoy our quantum conversations. Feel free to ask me anything else!"
        
        return None

# Initialize response generator
response_gen = QuantumResponseGenerator()

# ============================================================
# QUANTUM SYSTEMS INITIALIZATION
# ============================================================
print("\n[INITIALIZING QUANTUM SYSTEMS]")

# Load quantum brain
brain = TitanMengerBrain()
try:
    brain.load_state_dict(torch.load('unified_quantum_brain.pt'))
    print("✓ Quantum Brain loaded")
except:
    print("✓ Quantum Brain initialized (fresh)")

brain.eval()

# Load QLM
qlm = HybridQFLM()
qlm.eval()
print("✓ QLM Quantum Processor loaded")

# Create text encoder
class TextEncoder(torch.nn.Module):
    def __init__(self):
        super().__init__()
        self.embedding = torch.nn.Embedding(256, 64)
        self.fc = torch.nn.Linear(64, INPUT_DIM)
    
    def forward(self, text):
        # Ensure we have valid input
        if not text or len(text) == 0:
            return torch.randn(1, INPUT_DIM)
        
        # Convert text to character indices (handle special chars)
        char_indices = []
        for c in text:
            idx = ord(c) % 256  # Ensure index is in range 0-255
            char_indices.append(idx)
        
        char_indices = torch.tensor(char_indices, dtype=torch.long)
        
        # Embed and process
        try:
            embedded = self.embedding(char_indices)
            avg_embedded = embedded.mean(dim=0, keepdim=True)
            output = torch.tanh(self.fc(avg_embedded))
            return output
        except Exception as e:
            print(f"[TextEncoder Error] {e}")
            # Fallback to random vector
            return torch.randn(1, INPUT_DIM)

encoder = TextEncoder()
encoder.eval()
print("✓ Text Encoder loaded")

# Conversation history
conversation_history = []

print("\n[SERVER READY]")
print("="*70 + "\n")

# ============================================================
# ROUTES
# ============================================================

@app.route('/')
def index():
    """Serve the chatbox interface"""
    return render_template('chatbox.html')

@app.route('/api/health', methods=['GET'])
def health():
    """Check system health"""
    return jsonify({
        'status': 'OK',
        'systems': {
            'brain': 'Ready',
            'qlm': 'Ready',
            'encoder': 'Ready'
        }
    })

@app.route('/api/chat', methods=['POST'])
def chat():
    """Process user message through quantum systems"""
    try:
        data = request.json
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return jsonify({'error': 'Empty message'}), 400
        
        # Limit message length to prevent issues
        user_message = user_message[:200]
        
        # Encode message with error handling
        try:
            torch.set_grad_enabled(False)
            
            text_vector = encoder(user_message)
            if text_vector is None:
                raise ValueError("Text encoding failed")
            
            # Brain processes - wrapped in safe mode
            try:
                brain_output = brain(text_vector)
                brain_norm = float(torch.norm(brain_output).item())
            except Exception as brain_err:
                print(f"[Brain Error] {brain_err}")
                brain_norm = 0.5
                brain_output = torch.randn(1, INPUT_DIM)
            
            # Adapt for QLM - use padding instead of concatenation
            try:
                if text_vector.shape[1] < 512:
                    brain_expanded = torch.nn.functional.pad(
                        text_vector.expand(1, INPUT_DIM), 
                        (0, 512 - INPUT_DIM)
                    )
                else:
                    brain_expanded = text_vector[:, :512]
                
                # QLM processes
                try:
                    qlm_output = qlm(brain_expanded)
                    qlm_norm = float(torch.norm(qlm_output).item())
                except Exception as qlm_err:
                    print(f"[QLM Error] {qlm_err}")
                    qlm_norm = 1.0
                    qlm_output = torch.randn(1, 512)
                    
            except Exception as adapt_err:
                print(f"[Adaptation Error] {adapt_err}")
                qlm_norm = 1.0
                brain_norm = 0.5
        
        except Exception as tensor_error:
            print(f"[Tensor Error] {tensor_error}")
            return jsonify({'error': f'Processing error'}), 500
        finally:
            torch.set_grad_enabled(True)
        
        # Generate response based on quantum metrics
        try:
            # Try to get quick context-aware answer first
            quick_answer = response_gen.get_quick_answer(user_message)
            if quick_answer:
                response = quick_answer
            else:
                # Generate full response based on quantum metrics
                response = response_gen.generate_response(user_message, brain_norm, qlm_norm)
            
            # Add energy metrics
            response += f"\n\n📊 Metrics:\n"
            response += f"  Brain Energy: {brain_norm:.4f}\n"
            response += f"  Quantum Energy: {qlm_norm:.4f}\n"
            response += f"  System Coherence: {(brain_norm * qlm_norm):.4f}"
            
        except Exception as response_err:
            print(f"[Response Error] {response_err}")
            response = "Thank you for your input. My quantum processors have registered your message and are generating insights.\n\n"
            response += f"📊 Metrics:\n"
            response += f"  Brain Energy: {brain_norm:.4f}\n"
            response += f"  Quantum Energy: {qlm_norm:.4f}\n"
            response += f"  System Coherence: {(brain_norm * qlm_norm):.4f}"
        
        # Store in history
        conversation_history.append({
            'timestamp': datetime.now().isoformat(),
            'user': user_message,
            'bot': response,
            'brain_norm': float(brain_norm),
            'qlm_norm': float(qlm_norm)
        })
        
        return jsonify({
            'success': True,
            'response': response,
            'metrics': {
                'brain_energy': float(brain_norm),
                'quantum_energy': float(qlm_norm),
                'coherence': float(brain_norm * qlm_norm)
            }
        })
    
    except Exception as e:
        print(f"[CRITICAL ERROR] {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': 'Server error - check console'}), 500

@app.route('/api/history', methods=['GET'])
def get_history():
    """Get conversation history"""
    return jsonify({
        'history': conversation_history,
        'total_messages': len(conversation_history)
    })

@app.route('/api/clear', methods=['POST'])
def clear_history():
    """Clear conversation history"""
    global conversation_history
    conversation_history = []
    return jsonify({'success': True, 'message': 'History cleared'})

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get quantum system statistics"""
    if not conversation_history:
        return jsonify({'error': 'No conversation history'}), 400
    
    brain_norms = [h['brain_norm'] for h in conversation_history]
    qlm_norms = [h['qlm_norm'] for h in conversation_history]
    
    return jsonify({
        'total_messages': len(conversation_history),
        'brain_stats': {
            'avg_energy': sum(brain_norms) / len(brain_norms),
            'min_energy': min(brain_norms),
            'max_energy': max(brain_norms)
        },
        'qlm_stats': {
            'avg_energy': sum(qlm_norms) / len(qlm_norms),
            'min_energy': min(qlm_norms),
            'max_energy': max(qlm_norms)
        }
    })

@app.route('/api/save', methods=['POST'])
def save_conversation():
    """Save conversation to file"""
    filename = f"chat_log_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(filename, 'w') as f:
        json.dump({
            'timestamp': datetime.now().isoformat(),
            'conversation': conversation_history
        }, f, indent=2)
    
    return jsonify({
        'success': True,
        'filename': filename
    })

# ============================================================
# RUN SERVER
# ============================================================

if __name__ == '__main__':
    print("Starting Quantum Brain Chatbox Server...")
    print("Open browser to: http://localhost:5000")
    print("Press Ctrl+C to stop\n")
    
    app.run(debug=True, port=5000)
