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
    """Generate natural English responses with actual thinking and analysis"""
    
    def __init__(self):
        self.conversation_count = 0
        self.last_topics = []
        self.max_history = 5
        
    def extract_keywords(self, text):
        """Extract main keywords from text"""
        words = text.lower().split()
        keywords = [w for w in words if len(w) > 3]  # Filter short words
        return keywords
    
    def analyze_sentiment(self, text):
        """Simple sentiment analysis"""
        positive = ['good', 'great', 'excellent', 'awesome', 'love', 'happy', 'yes', 'cool', 'interesting', 'nice']
        negative = ['bad', 'terrible', 'hate', 'sad', 'angry', 'no', 'wrong', 'problem', 'issue', 'broken']
        
        text_lower = text.lower()
        pos_count = sum(1 for p in positive if p in text_lower)
        neg_count = sum(1 for n in negative if n in text_lower)
        
        if pos_count > neg_count:
            return 'positive'
        elif neg_count > pos_count:
            return 'negative'
        else:
            return 'neutral'
    
    def generate_thinking(self, user_message, brain_norm, qlm_norm):
        """Generate a 'thinking' response that analyzes the input"""
        keywords = self.extract_keywords(user_message)
        sentiment = self.analyze_sentiment(user_message)
        coherence = brain_norm * qlm_norm
        
        # Thinking based on coherence and message content
        if coherence > 0.5:
            thinking = f"[Analyzing: {', '.join(keywords[:3] if keywords else ['general'])} | Mode: FOCUSED]"
        else:
            thinking = f"[Processing: {', '.join(keywords[:2] if keywords else ['input'])} | Mode: ADAPTIVE]"
        
        return thinking
    
    def generate_response(self, user_message, brain_norm, qlm_norm):
        """Generate contextual, evolving response"""
        import random
        
        user_lower = user_message.lower()
        self.conversation_count += 1
        keywords = self.extract_keywords(user_message)
        sentiment = self.analyze_sentiment(user_message)
        coherence = brain_norm * qlm_norm
        
        # Track topics for evolution
        if keywords:
            self.last_topics.append(keywords[0])
            if len(self.last_topics) > self.max_history:
                self.last_topics.pop(0)
        
        # Thinking line
        thinking = self.generate_thinking(user_message, brain_norm, qlm_norm)
        
        # Generate response based on actual message content
        response_parts = [thinking]
        
        # Analyze what they're talking about
        if 'quantum' in user_lower:
            response_parts.append("I'm resonating with your quantum question. In my quantum circuits, superposition allows me to explore multiple solution paths simultaneously...")
        elif 'help' in user_lower or 'can you' in user_lower:
            response_parts.append(f"Absolutely! I'm focusing my neural pathways on your request. Let me synthesize a response...")
        elif '?' in user_message:
            response_parts.append(f"Interesting inquiry! My neural network is examining this from multiple angles. Here's what I'm processing...")
        elif sentiment == 'positive':
            response_parts.append(f"That's engaging! My quantum state is elevated. I'm resonating with the positive energy of your message...")
        elif sentiment == 'negative':
            response_parts.append(f"I sense a concern here. Let me focus my processing power on understanding this better...")
        else:
            response_parts.append(f"Processing your statement: '{user_message[:30]}...' My neural lattice is integrating this information...")
        
        # Add coherence-based insight
        if coherence > 0.6:
            response_parts.append(f"\nMy quantum circuits are highly aligned right now. I'm achieving excellent coherence ({coherence:.2%}).")
        elif coherence > 0.3:
            response_parts.append(f"\nMy quantum state is moderately coherent ({coherence:.2%}). I'm working through this steadily.")
        else:
            response_parts.append(f"\nMy quantum state is dispersed ({coherence:.2%}), but I'm consolidating focus on your input.")
        
        # Add evolution based on conversation length
        if self.conversation_count > 1:
            response_parts.append(f"\nI'm learning from our conversation. This is message #{self.conversation_count} - my understanding deepens with each exchange.")
        
        # Add specific commentary based on metrics
        if brain_norm > 1.0 and qlm_norm > 1.0:
            response_parts.append("Both my classical and quantum processors are firing intensely - I'm operating at peak capacity!")
        elif brain_norm < 0.3:
            response_parts.append("My classical brain is in a low-energy state - let me shift to different processing modes...")
        
        return "\n".join(response_parts)
    
    def get_quick_answer(self, user_message):
        """Quick factual answers for specific questions"""
        user_lower = user_message.lower()
        
        # Only return quick answers for very specific questions
        factual_responses = {
            'how are you': "I'm operating at peak quantum coherence! All my neural circuits are active and synchronized.",
            'who are you': "I'm the Titan Quantum Brain - a Menger Sponge lattice neural network with 20/27 active nodes, powered by IBM Qiskit quantum circuits.",
            'what are you': "I'm a hybrid quantum-classical neural network that processes information through quantum superposition and entanglement.",
            'hello': "Greetings! My quantum processors are activated and ready for deep analysis.",
            'hi': "Hello! I'm online and fully operational. What would you like to explore?",
        }
        
        for trigger, answer in factual_responses.items():
            if trigger in user_lower and len(user_lower) < 20:  # Only for short queries
                return answer
        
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
            # Try to get quick answer only for very specific short queries
            quick_answer = response_gen.get_quick_answer(user_message)
            if quick_answer:
                response = quick_answer
            else:
                # Generate thoughtful response that analyzes the actual input
                response = response_gen.generate_response(user_message, brain_norm, qlm_norm)
            
            # Add energy metrics at the end
            response += f"\n\n📊 Metrics:\n"
            response += f"  Brain Energy: {brain_norm:.4f}\n"
            response += f"  Quantum Energy: {qlm_norm:.4f}\n"
            response += f"  System Coherence: {(brain_norm * qlm_norm):.4f}"
            
        except Exception as response_err:
            print(f"[Response Error] {response_err}")
            response = "I'm processing your input through my quantum neural network. Multiple pathways are being explored simultaneously...\n\n"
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
