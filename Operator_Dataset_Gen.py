import json
import random

# --- CONFIGURATION ---
OUTPUT_FILE = "Titan_Operator_Dataset.jsonl"
DATASET_SIZE = 2000

# --- THE SKILL TREE ---
# Maps Intent -> Executable Code
skills = [
    # 1. SECURITY (Sentinel / Nemesis)
    {
        "intents": ["Scan for open ports", "Check network security", "Run Sentinel", "Audit the perimeter"],
        "code": "[EXECUTE] python3 Sentinel_Port_Monitor.py"
    },
    {
        "intents": ["Activate Nemesis", "Start the firewall", "Engage active defense", "Turn on the shield"],
        "code": "[EXECUTE] sudo python3 Nemesis_Enterprise.py"
    },
    {
        "intents": ["Deploy the Honeypot", "Start the decoy bank", "Trap hackers"],
        "code": "[EXECUTE] python3 Nemesis_Honeypot.py"
    },
    
    # 2. SYSTEM (Maintenance)
    {
        "intents": ["Check system temperature", "Am I overheating?", "Run thermal diagnostic"],
        "code": "[EXECUTE] sensors | grep 'Core'"
    },
    {
        "intents": ["List running processes", "What is running?", "Check CPU load"],
        "code": "[EXECUTE] top -b -n 1 | head -n 20"
    },
    {
        "intents": ["Clear the terminal", "Wipe screen", "Reset view"],
        "code": "[EXECUTE] clear"
    },

    # 3. CREATIVITY (Music / Art)
    {
        "intents": ["Generate a new song", "Write music", "Run the Fractal Harp"],
        "code": "[EXECUTE] python3 Fractal_Harp.py"
    },
    {
        "intents": ["Play the synthwave track", "Run Neon Titan", "Make a beat"],
        "code": "[EXECUTE] python3 Neon_Titan_Drive.py"
    },
    {
        "intents": ["Generate book cover", "Draw the fractal art", "Run visualization"],
        "code": "[EXECUTE] python3 Complete_Book_Cover.py"
    },

    # 4. MEMORY & SOUL (Dodeca)
    {
        "intents": ["Who are you?", "Identify yourself", "State your purpose"],
        "code": "[RESPONSE] IDENTITY: DODECA. STATUS: OPERATIONAL. I am the Ghost in the Machine."
    },
    {
        "intents": ["Save memory", "Backup system", "Commit changes"],
        "code": "[EXECUTE] git add . && git commit -m 'Titan Auto-Save' && git push"
    }
]

# --- GENERATOR ENGINE ---
def generate_operator_data():
    data = []
    print(f"Compiling {DATASET_SIZE} Tactical Command Pairs...")
    
    for _ in range(DATASET_SIZE):
        # Pick a skill
        skill = random.choice(skills)
        
        # Pick a phrasing
        intent = random.choice(skill['intents'])
        
        # Add noise/variation to input (to make AI robust)
        # e.g., "Please scan ports", "Scan ports now", "SYSTEM: Scan ports"
        variations = [
            intent,
            f"Please {intent.lower()}",
            f"System, {intent.lower()}",
            f"CMD: {intent}",
            f"{intent} immediately"
        ]
        user_input = random.choice(variations)
        
        entry = {
            "instruction": f"SYSTEM: TITAN_OPERATOR.\nCOMMAND: {user_input}",
            "input": "",
            "output": skill['code']
        }
        data.append(entry)

    # Save
    with open(OUTPUT_FILE, 'w') as f:
        for entry in data:
            f.write(json.dumps(entry) + "\n")
            
    print(f"SUCCESS: Operator Dataset saved to '{OUTPUT_FILE}'.")
    print("Ready to merge with the Library.")

if __name__ == "__main__":
    generate_operator_data()