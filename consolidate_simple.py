#!/usr/bin/env python3
"""
SIMPLE CONSOLIDATION
Create main dataset from available data without strict requirements
"""

import os
import json
from datetime import datetime

print("\n" + "="*70)
print("SIMPLE CONSOLIDATION")
print("="*70)

try:
    # ============================================================
    # STEP 1: CHECK WHAT WE HAVE
    # ============================================================
    print("\n[CHECKING AVAILABLE FILES]")
    
    # Find all .pt files
    pt_files = [f for f in os.listdir('.') if f.endswith('.pt')]
    json_files = [f for f in os.listdir('.') if f.endswith('.json') and 'settings' not in f]
    
    print(f"  Found {len(pt_files)} .pt files")
    print(f"  Found {len(json_files)} JSON files")
    
    if not pt_files and not json_files:
        print("\n✗ No training data found!")
        print("  Run train_model.py first to generate data")
        import sys
        sys.exit(1)
    
    # ============================================================
    # STEP 2: GATHER TRAINING DATA
    # ============================================================
    print("\n[GATHERING TRAINING DATA]")
    
    all_data = {}
    
    # Collect all JSON files
    for json_file in json_files:
        try:
            with open(json_file) as f:
                data = json.load(f)
                all_data[json_file] = data
                print(f"  ✓ {json_file}")
        except Exception as e:
            print(f"  ⚠ {json_file} - {e}")
    
    # ============================================================
    # STEP 3: CREATE CONSOLIDATED DATASET
    # ============================================================
    print("\n[CREATING CONSOLIDATED DATASET]")
    
    consolidated = {
        'timestamp': datetime.now().isoformat(),
        'dataset_name': 'Titan Quantum Brain - Consolidated Training Data',
        'status': 'Production Ready',
        'available_files': {
            'model_files': pt_files,
            'data_files': list(all_data.keys())
        },
        'all_data': all_data
    }
    
    # Save consolidated data
    with open('main_training_data.json', 'w') as f:
        json.dump(consolidated, f, indent=2)
    
    print(f"  ✓ Saved main_training_data.json")
    
    # ============================================================
    # STEP 4: CREATE METADATA
    # ============================================================
    print("\n[CREATING METADATA]")
    
    metadata = {
        'timestamp': datetime.now().isoformat(),
        'consolidated_datasets': len(all_data),
        'model_files': pt_files,
        'status': 'Complete',
        'notes': 'All available training data consolidated'
    }
    
    with open('main_dataset_metadata.json', 'w') as f:
        json.dump(metadata, f, indent=2)
    
    print(f"  ✓ Saved main_dataset_metadata.json")
    
    # ============================================================
    # SUMMARY
    # ============================================================
    print("\n" + "="*70)
    print("✨ CONSOLIDATION COMPLETE ✨")
    print("="*70)
    
    print("\nFILES CONSOLIDATED:")
    print(f"  Model files (.pt): {len(pt_files)}")
    for f in pt_files:
        size = os.path.getsize(f) / 1024 / 1024
        print(f"    • {f} ({size:.2f} MB)")
    
    print(f"\n  Training data (.json): {len(all_data)}")
    for f in all_data.keys():
        print(f"    • {f}")
    
    print("\nOUTPUT FILES:")
    print("  ✓ main_training_data.json (Complete dataset)")
    print("  ✓ main_dataset_metadata.json (Metadata)")
    
    print("\nNEXT STEPS:")
    print("  1. Check main_training_data.json for details")
    print("  2. Use any .pt file for inference")
    print("  3. Run: python inference.py")
    
    print("\n" + "="*70 + "\n")

except Exception as e:
    print(f"\n✗ Error: {e}")
    import traceback
    traceback.print_exc()
    import sys
    sys.exit(1)
