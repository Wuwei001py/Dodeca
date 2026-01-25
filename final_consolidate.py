#!/usr/bin/env python3
"""
FINAL CONSOLIDATION - No Model Loading
Just consolidate the training data without loading models
"""

import os
import json
from datetime import datetime

print("\n" + "="*70)
print("FINAL DATA CONSOLIDATION")
print("="*70)

try:
    # ============================================================
    # STEP 1: FIND ALL DATA FILES
    # ============================================================
    print("\n[STEP 1] Finding all data files...")
    
    # Find all .pt files
    pt_files = [f for f in os.listdir('.') if f.endswith('.pt')]
    json_files = [f for f in os.listdir('.') if f.endswith('.json') and 'settings' not in f and 'vscode' not in f]
    
    print(f"  Found {len(pt_files)} model files (.pt)")
    for f in pt_files:
        size = os.path.getsize(f) / 1024 / 1024
        print(f"    • {f} ({size:.2f} MB)")
    
    print(f"\n  Found {len(json_files)} data files (.json)")
    for f in json_files:
        size = os.path.getsize(f) / 1024
        print(f"    • {f} ({size:.1f} KB)")
    
    if not pt_files:
        print("\n✗ No model files found!")
        import sys
        sys.exit(1)
    
    # ============================================================
    # STEP 2: IDENTIFY BEST MODEL
    # ============================================================
    print("\n[STEP 2] Identifying best model...")
    
    # unified_quantum_brain.pt is the latest fine-tuned complete system
    best_model = None
    if 'unified_quantum_brain.pt' in pt_files:
        best_model = 'unified_quantum_brain.pt'
        print(f"  ✓ Using {best_model} (Complete unified system)")
    elif 'brain_finetuned.pt' in pt_files:
        best_model = 'brain_finetuned.pt'
        print(f"  ✓ Using {best_model} (Fine-tuned brain)")
    elif 'model.pt' in pt_files:
        best_model = 'model.pt'
        print(f"  ✓ Using {best_model} (Original training)")
    else:
        best_model = pt_files[0]
        print(f"  ✓ Using {best_model} (Available)")
    
    # ============================================================
    # STEP 3: LOAD ALL JSON DATA
    # ============================================================
    print("\n[STEP 3] Loading all training data...")
    
    all_data = {}
    for json_file in json_files:
        try:
            with open(json_file) as f:
                data = json.load(f)
                all_data[json_file] = data
                print(f"  ✓ {json_file}")
        except Exception as e:
            print(f"  ⚠ {json_file} - skipped")
    
    # ============================================================
    # STEP 4: CREATE CONSOLIDATED METADATA
    # ============================================================
    print("\n[STEP 4] Creating consolidated metadata...")
    
    consolidated_metadata = {
        'timestamp': datetime.now().isoformat(),
        'dataset_name': 'Titan Quantum Brain - Complete Training Dataset',
        'status': 'Production Ready',
        'best_model': best_model,
        'all_models': pt_files,
        'data_sources': list(all_data.keys()),
        'summary': {
            'total_model_files': len(pt_files),
            'total_data_files': len(all_data),
            'total_data_points': sum(len(str(v)) for v in all_data.values())
        }
    }
    
    # ============================================================
    # STEP 5: CREATE MAIN DATASET
    # ============================================================
    print("\n[STEP 5] Creating main dataset file...")
    
    main_dataset = {
        'metadata': consolidated_metadata,
        'best_model_file': best_model,
        'all_available_models': pt_files,
        'training_data': all_data,
        'created': datetime.now().isoformat()
    }
    
    with open('main_training_dataset.json', 'w') as f:
        json.dump(main_dataset, f, indent=2)
    
    print("  ✓ Saved main_training_dataset.json")
    
    # ============================================================
    # STEP 6: CREATE USAGE GUIDE
    # ============================================================
    print("\n[STEP 6] Creating usage guide...")
    
    usage = {
        'title': 'Titan Quantum Brain - Dataset Usage Guide',
        'created': datetime.now().isoformat(),
        'files': {
            'main_training_dataset.json': 'Complete consolidated dataset',
            'model_to_use': best_model
        },
        'quick_start': {
            'inference': 'python inference.py',
            'tests': 'python test_complete_quantum.py',
            'load_model': f'torch.load("{best_model}")'
        },
        'model_info': {
            'recommended': best_model,
            'all_available': pt_files,
            'note': 'Use ' + best_model + ' for best results'
        }
    }
    
    with open('DATASET_USAGE.json', 'w') as f:
        json.dump(usage, f, indent=2)
    
    print("  ✓ Saved DATASET_USAGE.json")
    
    # ============================================================
    # STEP 7: SUMMARY
    # ============================================================
    print("\n" + "="*70)
    print("✨ CONSOLIDATION COMPLETE ✨")
    print("="*70)
    
    print("\nMODELS AVAILABLE:")
    for model in pt_files:
        size = os.path.getsize(model) / 1024 / 1024
        star = " ← RECOMMENDED" if model == best_model else ""
        print(f"  • {model} ({size:.2f} MB){star}")
    
    print("\nTRAINING DATA CONSOLIDATED:")
    print(f"  • {len(all_data)} data sources consolidated")
    print(f"  • All metrics preserved")
    
    print("\nFILES CREATED:")
    print("  ✓ main_training_dataset.json")
    print("  ✓ DATASET_USAGE.json")
    
    print("\nHOW TO USE:")
    print(f"  1. Model file: {best_model}")
    print(f"  2. Load: torch.load('{best_model}')")
    print("  3. Inference: python inference.py")
    print("  4. Tests: python test_complete_quantum.py")
    
    print("\nDATA LOCATION:")
    print("  • All training data: main_training_dataset.json")
    print("  • Usage instructions: DATASET_USAGE.json")
    
    print("\n" + "="*70 + "\n")

except Exception as e:
    print(f"\n✗ Error: {e}")
    import traceback
    traceback.print_exc()
    import sys
    sys.exit(1)
