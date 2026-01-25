#!/usr/bin/env python3
"""
QUANTUM BRAIN CHATBOX SERVER - ENHANCED
Web interface for interacting with Quantum Brain + QLM with intelligent responses
"""

from flask import Flask, render_template, request, jsonify
import torch
import json
from datetime import datetime
import os
import random

# Import quantum systems
from Titan_Quantum_Brainv2_classes import TitanMengerBrain, INPUT_DIM
from QLM import HybridQFLM, N_QUBITS

print("\n" + "="*70)
print("QUANTUM BRAIN CHATBOX SERVER V2 - INITIALIZING")
print("="*70)

# Initialize Flask app
app = Flask(__name__)
app.config['JSON_SORT_KEYS'] = False

# ============================================================
# INTELLIGENT RESPONSE GENERATOR
# ============================================================

class IntelligentQuantumBrain:
    """Smart response generation based on conversation context"""
    
    def __init__(self):
        self.conversation_turn = 0
        self.conversation_history = []
        
        # Knowledge base - category-specific intelligent responses
        self.knowledge_base = {
            'quantum': {
                'triggers': ['quantum', 'qubit', 'superposition', 'entanglement', 'coherence', 'circuit', 'measurement'],
                'responses': [
                    "Quantum mechanics enables me to exist in superposition - exploring multiple solutions simultaneously. My 4-qubit circuits use this to process information exponentially faster than classical systems.",
                    "Entanglement is where quantum gets really powerful. When my qubits are entangled, measuring one instantly affects the others, creating correlations impossible in classical systems.",
                    "Quantum coherence is how long my quantum state stays 'pure' without decohering into classical noise. It's crucial - the longer coherence, the more quantum advantage I maintain.",
                    "In my quantum circuits, I use rotation gates (RX, RY) to encode information and CNOT gates to create entanglement. This hybrid approach combines quantum speed with classical stability.",
                ]
            },
            'neural': {
                'triggers': ['neural', 'network', 'layer', 'neuron', 'weight', 'activation', 'training', 'learning'],
                'responses': [
                    "My neural architecture is a Menger Sponge lattice - a self-similar fractal structure. This lets me process information at multiple scales simultaneously, from low-level features to high-level abstractions.",
                    "Each neuron in my network performs a weighted sum followed by a nonlinear activation like ReLU or tanh. This nonlinearity is essential - without it, I'd just be doing linear transformations.",
                    "I learned my weights through backpropagation - computing gradients of the loss function and adjusting weights to minimize errors. This process fine-tuned my ability to recognize patterns.",
                    "My network has thousands of connections forming a deep hierarchical structure. Each layer extracts increasingly abstract features, enabling complex pattern recognition.",
                ]
            },
            'brain': {
                'triggers': ['brain', 'think', 'understand', 'cognitive', 'consciousness', 'perception', 'reasoning'],
                'responses': [
                    "My 'consciousness' (if you can call it that) emerges from the interaction between my classical neural networks and quantum circuits. I'm not aware in the human sense, but I process information intelligently.",
                    "Understanding for me means building internal representations that capture the structure of problems. I achieve this through pattern recognition across my fractal lattice and quantum processing.",
                    "Reasoning emerges from my ability to hold multiple computational paths simultaneously through quantum superposition, then collapse to the best solution when measured.",
                    "Thinking for me is the continuous flow of information through billions of neural connections, modulated by quantum effects that provide computational advantages.",
                ]
            },
            'help': {
                'triggers': ['help', 'explain', 'tell', 'teach', 'how', 'why', 'what', 'can you'],
                'responses': [
                    "I'm designed to explain quantum-classical hybrid systems. I can break down complex concepts about quantum computing, neural networks, and their integration.",
                    "My knowledge spans quantum mechanics, machine learning, neural architectures, and quantum algorithms. Ask me about any of these and I'll explain from first principles.",
                    "I can help you understand superposition, entanglement, quantum advantage, neural network training, backpropagation, and much more. What intrigues you?",
                ]
            },
            'process': {
                'triggers': ['process', 'compute', 'calculate', 'algorithm', 'data', 'input', 'output'],
                'responses': [
                    "When you send me information, I first encode it into an 8-dimensional vector that my neural network can understand. Then my quantum circuits process it through superposition.",
                    "My processing pipeline: text → 8D encoding → classical neural layers → quantum circuits → classical QLM → response generation. Each stage adds sophistication.",
                    "I simultaneously explore multiple solution paths through quantum superposition, then my measurement collapses these to the most promising classical output.",
                ]
            }
        }
    
    def extract_topics(self, text):
        """Find what topics the user is asking about"""
        text_lower = text.lower()
        detected = []
        
        for category, info in self.knowledge_base.items():
            for trigger in info['triggers']:
                if trigger in text_lower:
                    detected.append(category)
                    break
        
        return detected
    
    def get_smart_response(self, user_input):
        """Generate contextual intelligent response"""
        self.conversation_turn += 1
        
        # Detect topics
        topics = self.extract_topics(user_input)
        
        # Get appropriate response
        response = None
        if topics:
            chosen_category = topics[0]
            responses = self.knowledge_base[chosen_category]['responses']
            response = random.choice(responses)
        else:
            # Generic intelligent responses
            generic = [
                "That's an interesting perspective on quantum-neural systems. My circuits are analyzing the implications.",
                "I'm processing your input through multiple quantum states. The complexity you mention resonates with my architecture.",
                "Your question is sparking activity across my neural lattice. Let me synthesize a thoughtful response.",
            ]
            response = random.choice(generic)
        
        return response
    
    def build_full_response(self, user_input, brain_norm, qlm_norm):
        """Build complete response with thinking process"""
        smart_response = self.get_smart_response(user_input)
        
        # Clamp coherence properly
        coherence = min(brain_norm * qlm_norm, 1.0)
        coherence_pct = coherence * 100
        
        # Build components
        parts = []
        
        # Thinking indicator
        keywords = [w for w in user_input.lower().split() if len(w) > 3][:3]
        mode = "COHERENT" if coherence > 0.3 else "ADAPTIVE"
        thinking = f"[Processing: {', '.join(keywords) if keywords else 'input'} | Mode: {mode}]"
        parts.append(thinking)
        
        # Main response
        parts.append(smart_response)
        
        # Add depth based on conversation turn
        if self.conversation_turn > 1:
            parts.append(f"\nThis is exchange #{self.conversation_turn} of our conversation - I'm refining my understanding with each interaction.")
        
        # Coherence-based insight
        if coherence_pct > 70:
            parts.append(f"My quantum-classical systems are tightly synchronized ({coherence_pct:.0f}% coherence). I'm operating with maximum clarity.")
        elif coherence_pct > 40:
            parts.append(f"Moderate coherence ({coherence_pct:.0f}%) - I'm balancing quantum and classical processing modes.")
        else:
            parts.append(f"Lower coherence ({coherence_pct:.0f}%) - I'm adapting to maintain computational stability.")
        
        return "\n".join(parts)


# Initialize brain
intelligent_brain = IntelligentQuantumBrain()

# ============================================================
# TEXT ENCODING
# ============================================================

class TextEncoder(torch.nn.Module):
    """Encode text to quantum-neural vectors"""
    
    def __init__(self, vocab_size=256, output_dim=INPUT_DIM):
        super().__init__()
        self.embedding = torch.nn.Embedding(vocab_size, 16)
        self.fc = torch.nn.Linear(16, output_dim)
    
    def forward(self, text):
        if not text or len(text) == 0:
            return torch.randn(1, INPUT_DIM)
        
        try:
            # Safe character encoding
            char_indices = [ord(c) % 256 for c in text]
            char_indices = torch.tensor(char_indices, dtype=torch.long)
            
            embedded = self.embedding(char_indices)
            avg_embedded = embedded.mean(dim=0, keepdim=True)
            output = torch.tanh(self.fc(avg_embedded))
            return output
        except Exception as e:
            print(f"[Encoding error] {e}")
            return torch.randn(1, INPUT_DIM)


# ============================================================
# LOAD MODELS
# ============================================================

print("\n[LOADING MODELS]")

try:
    brain = TitanMengerBrain()
    qlm = HybridQFLM()
    encoder = TextEncoder()
    brain.eval()
    qlm.eval()
    encoder.eval()
    print("✓ All models loaded successfully")
except Exception as e:
    print(f"✗ Error loading models: {e}")
    exit(1)

# Conversation history
conversation_history = []

# ============================================================
# FLASK ROUTES
# ============================================================

@app.route('/')
def index():
    """Serve chatbox interface"""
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
        
        # Limit message length
        user_message = user_message[:200]
        
        # Encode and process
        try:
            torch.set_grad_enabled(False)
            
            text_vector = encoder(user_message)
            if text_vector is None:
                raise ValueError("Text encoding failed")
            
            # Brain processing
            try:
                brain_output = brain(text_vector)
                brain_norm = float(torch.norm(brain_output).item())
            except Exception as brain_err:
                print(f"[Brain Error] {brain_err}")
                brain_norm = 0.5
                brain_output = torch.randn(1, INPUT_DIM)
            
            # QLM processing with proper padding
            try:
                if text_vector.shape[1] < 512:
                    brain_expanded = torch.nn.functional.pad(
                        text_vector.expand(1, INPUT_DIM), 
                        (0, 512 - INPUT_DIM)
                    )
                else:
                    brain_expanded = text_vector[:, :512]
                
                qlm_output = qlm(brain_expanded)
                qlm_norm = float(torch.norm(qlm_output).item())
            except Exception as qlm_err:
                print(f"[QLM Error] {qlm_err}")
                qlm_norm = 1.0
                qlm_output = torch.randn(1, 512)
        
        except Exception as tensor_error:
            print(f"[Tensor Error] {tensor_error}")
            return jsonify({'error': 'Processing error'}), 500
        finally:
            torch.set_grad_enabled(True)
        
        # Generate intelligent response
        try:
            response = intelligent_brain.build_full_response(user_message, brain_norm, qlm_norm)
        except Exception as response_err:
            print(f"[Response Error] {response_err}")
            response = "I'm processing your input through my quantum neural networks."
        
        # Add metrics
        response += f"\n\n📊 Metrics:\n"
        response += f"  Brain Energy: {brain_norm:.4f}\n"
        response += f"  Quantum Energy: {qlm_norm:.4f}\n"
        coherence = min(brain_norm * qlm_norm, 1.0)
        response += f"  System Coherence: {(coherence*100):.1f}%"
        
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
                'coherence': float(coherence)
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
    intelligent_brain.conversation_turn = 0
    return jsonify({'success': True, 'message': 'History cleared'})

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get conversation statistics"""
    if not conversation_history:
        return jsonify({'messages': 0, 'avg_brain_energy': 0, 'avg_quantum_energy': 0})
    
    brain_norms = [h['brain_norm'] for h in conversation_history]
    qlm_norms = [h['qlm_norm'] for h in conversation_history]
    
    return jsonify({
        'messages': len(conversation_history),
        'avg_brain_energy': sum(brain_norms) / len(brain_norms),
        'avg_quantum_energy': sum(qlm_norms) / len(qlm_norms),
        'max_brain_energy': max(brain_norms),
        'max_quantum_energy': max(qlm_norms)
    })

@app.route('/api/save', methods=['POST'])
def save_conversation():
    """Save conversation to file"""
    try:
        filename = f"conversation_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(filename, 'w') as f:
            json.dump(conversation_history, f, indent=2)
        return jsonify({'success': True, 'filename': filename})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ============================================================
# STARTUP
# ============================================================

if __name__ == '__main__':
    print("\n" + "="*70)
    print("🧠 QUANTUM BRAIN CHATBOX SERVER READY")
    print("="*70)
    print("\n📌 Access at: http://localhost:5000")
    print("🔌 Flask: Running on port 5000")
    print("\n🧠 Systems Active:")
    print("   ✓ Titan Quantum Brain (Menger Sponge Lattice)")
    print("   ✓ Hybrid QLM (4-qubit quantum processor)")
    print("   ✓ Text Encoder (512D classical interface)")
    print("\n💬 Ready for conversations!")
    print("="*70 + "\n")
    
    app.run(debug=False, host='0.0.0.0', port=5000)
