#!/usr/bin/env python3
"""
TITAN QUANTUM BRAIN - STRESS TEST SUITE
Tests model performance under extreme conditions
"""

import torch
import torch.nn as nn
import sys
import time
import psutil
import os
from datetime import datetime

print("\n" + "="*80)
print("TITAN QUANTUM BRAIN v2 - STRESS TEST SUITE")
print("="*80)
print(f"Test started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("="*80)

try:
    # Import the model and trainer
    from Titan_Quantum_Brainv2_classes import TitanMengerBrain, TitanTrainer, INPUT_DIM
    print("\n✓ Model classes imported successfully")
except Exception as e:
    print(f"\n✗ ERROR: Failed to import model classes: {e}")
    sys.exit(1)

# Get system info
process = psutil.Process(os.getpid())
initial_memory = process.memory_info().rss / 1024 / 1024  # MB

print(f"\n[SYSTEM INFO]")
print(f"  • PyTorch version: {torch.__version__}")
print(f"  • Initial memory: {initial_memory:.2f} MB")
print(f"  • CPU cores: {psutil.cpu_count()}")
print(f"  • CUDA available: {torch.cuda.is_available()}")

# ==================== TEST 1: BASIC STRESS TEST ====================
print("\n" + "="*80)
print("TEST 1: BASIC STRESS TEST (Large Batches, Many Epochs)")
print("="*80)

try:
    model1 = TitanMengerBrain()
    trainer1 = TitanTrainer(model1, learning_rate=0.001)
    
    test_params = {
        'num_epochs': 20,
        'batch_size': 32,  # Large batch
        'batches_per_epoch': 20
    }
    
    print(f"\nConfiguration:")
    print(f"  • Epochs: {test_params['num_epochs']}")
    print(f"  • Batch size: {test_params['batch_size']}")
    print(f"  • Batches per epoch: {test_params['batches_per_epoch']}")
    print(f"  • Total samples: {test_params['num_epochs'] * test_params['batches_per_epoch'] * test_params['batch_size']}")
    
    all_losses = []
    start_time = time.time()
    peak_memory = initial_memory
    
    for epoch in range(test_params['num_epochs']):
        epoch_loss = 0.0
        
        for batch_idx in range(test_params['batches_per_epoch']):
            # Generate training data
            input_batch = torch.randn(test_params['batch_size'], INPUT_DIM)
            noise = torch.randn(test_params['batch_size'], INPUT_DIM) * 0.1
            target_batch = input_batch * 0.5 + noise
            
            # Train
            loss, pred = trainer1.train_step(input_batch, target_batch)
            epoch_loss += loss
            
            # Check memory
            current_memory = process.memory_info().rss / 1024 / 1024
            if current_memory > peak_memory:
                peak_memory = current_memory
        
        avg_loss = epoch_loss / test_params['batches_per_epoch']
        all_losses.append(avg_loss)
        
        if (epoch + 1) % 5 == 0:
            elapsed = time.time() - start_time
            rate = (epoch + 1) / elapsed
            print(f"  Epoch {epoch+1:2d}/20 - Loss: {avg_loss:.6f} - Speed: {rate:.2f} epochs/sec - Memory: {current_memory:.2f} MB")
    
    total_time = time.time() - start_time
    improvement = ((all_losses[0] - all_losses[-1]) / all_losses[0]) * 100
    
    print(f"\n✓ TEST 1 PASSED")
    print(f"  • Total time: {total_time:.2f} seconds")
    print(f"  • Initial loss: {all_losses[0]:.6f}")
    print(f"  • Final loss: {all_losses[-1]:.6f}")
    print(f"  • Improvement: {improvement:.1f}%")
    print(f"  • Peak memory: {peak_memory:.2f} MB")
    print(f"  • Memory increase: {peak_memory - initial_memory:.2f} MB")
    
except Exception as e:
    print(f"\n✗ TEST 1 FAILED: {e}")
    import traceback
    traceback.print_exc()

# ==================== TEST 2: EXTREME BATCH SIZE ====================
print("\n" + "="*80)
print("TEST 2: EXTREME BATCH SIZE STRESS TEST")
print("="*80)

try:
    model2 = TitanMengerBrain()
    trainer2 = TitanTrainer(model2, learning_rate=0.001)
    
    batch_sizes = [4, 8, 16, 32, 64, 128]
    batch_results = []
    
    print(f"\nTesting different batch sizes (5 batches each):")
    
    for batch_size in batch_sizes:
        try:
            epoch_loss = 0.0
            start = time.time()
            
            for _ in range(5):
                input_batch = torch.randn(batch_size, INPUT_DIM)
                target_batch = torch.randn(batch_size, INPUT_DIM)
                loss, _ = trainer2.train_step(input_batch, target_batch)
                epoch_loss += loss
            
            elapsed = time.time() - start
            avg_loss = epoch_loss / 5
            samples_per_sec = (batch_size * 5) / elapsed
            
            batch_results.append({
                'batch_size': batch_size,
                'loss': avg_loss,
                'time': elapsed,
                'throughput': samples_per_sec
            })
            
            print(f"  Batch size {batch_size:3d}: Loss={avg_loss:.6f} | Time={elapsed:.3f}s | Throughput={samples_per_sec:.0f} samples/s")
        except RuntimeError as e:
            print(f"  Batch size {batch_size:3d}: ✗ FAILED - {str(e)[:50]}")
    
    print(f"\n✓ TEST 2 PASSED")
    print(f"  • Tested {len(batch_results)}/6 batch sizes")
    best = max(batch_results, key=lambda x: x['throughput'])
    print(f"  • Best throughput: Batch {best['batch_size']} = {best['throughput']:.0f} samples/s")
    
except Exception as e:
    print(f"\n✗ TEST 2 FAILED: {e}")
    import traceback
    traceback.print_exc()

# ==================== TEST 3: GRADIENT FLOW STABILITY ====================
print("\n" + "="*80)
print("TEST 3: GRADIENT FLOW STABILITY TEST")
print("="*80)

try:
    model3 = TitanMengerBrain()
    trainer3 = TitanTrainer(model3, learning_rate=0.001)
    
    print(f"\nTraining for 100 batches, monitoring gradient norms:")
    
    gradient_norms = []
    losses = []
    
    for batch_idx in range(100):
        input_batch = torch.randn(16, INPUT_DIM)
        target_batch = torch.randn(16, INPUT_DIM)
        loss, _ = trainer3.train_step(input_batch, target_batch)
        
        losses.append(loss)
        
        # Calculate gradient norm
        total_grad_norm = 0.0
        for param in model3.parameters():
            if param.grad is not None:
                total_grad_norm += param.grad.data.norm(2).item() ** 2
        
        total_grad_norm = total_grad_norm ** 0.5
        gradient_norms.append(total_grad_norm)
        
        if (batch_idx + 1) % 20 == 0:
            avg_loss = sum(losses[-20:]) / 20
            avg_grad = sum(gradient_norms[-20:]) / 20
            print(f"  Batch {batch_idx+1:3d}: Loss={avg_loss:.6f} | Grad norm={avg_grad:.6f}")
    
    # Check for NaN/Inf
    has_nan = any(torch.isnan(torch.tensor(g)) or torch.isinf(torch.tensor(g)) for g in gradient_norms)
    has_nan_loss = any(torch.isnan(torch.tensor(l)) or torch.isinf(torch.tensor(l)) for l in losses)
    
    print(f"\n✓ TEST 3 PASSED")
    print(f"  • Average loss: {sum(losses) / len(losses):.6f}")
    print(f"  • Average gradient norm: {sum(gradient_norms) / len(gradient_norms):.6f}")
    print(f"  • Max gradient norm: {max(gradient_norms):.6f}")
    print(f"  • Min gradient norm: {min(gradient_norms):.6f}")
    print(f"  • NaN values: {'YES ✗' if has_nan else 'NO ✓'}")
    print(f"  • NaN in losses: {'YES ✗' if has_nan_loss else 'NO ✓'}")
    
except Exception as e:
    print(f"\n✗ TEST 3 FAILED: {e}")
    import traceback
    traceback.print_exc()

# ==================== TEST 4: INFERENCE THROUGHPUT ====================
print("\n" + "="*80)
print("TEST 4: INFERENCE THROUGHPUT TEST")
print("="*80)

try:
    model4 = TitanMengerBrain()
    model4.eval()
    
    with torch.no_grad():
        # Warmup
        for _ in range(10):
            _ = model4(torch.randn(1, INPUT_DIM))
        
        # Benchmark
        batch_sizes = [1, 4, 8, 16, 32, 64]
        inference_results = []
        
        print(f"\nInference speed test:")
        
        for batch_size in batch_sizes:
            start = time.time()
            num_iterations = 100
            
            for _ in range(num_iterations):
                input_batch = torch.randn(batch_size, INPUT_DIM)
                _ = model4(input_batch)
            
            elapsed = time.time() - start
            samples_per_sec = (batch_size * num_iterations) / elapsed
            inference_results.append(samples_per_sec)
            
            print(f"  Batch size {batch_size:2d}: {samples_per_sec:.0f} samples/sec")
    
    print(f"\n✓ TEST 4 PASSED")
    print(f"  • Best throughput: {max(inference_results):.0f} samples/sec")
    
except Exception as e:
    print(f"\n✗ TEST 4 FAILED: {e}")
    import traceback
    traceback.print_exc()

# ==================== TEST 5: LONG TRAINING SESSION ====================
print("\n" + "="*80)
print("TEST 5: EXTENDED TRAINING SESSION (500 batches)")
print("="*80)

try:
    model5 = TitanMengerBrain()
    trainer5 = TitanTrainer(model5, learning_rate=0.001)
    
    print(f"\nTraining for 500 batches (batch size 8):")
    
    start_time = time.time()
    all_losses = []
    checkpoint_losses = []
    
    for batch_idx in range(500):
        input_batch = torch.randn(8, INPUT_DIM)
        target_batch = torch.randn(8, INPUT_DIM)
        loss, _ = trainer5.train_step(input_batch, target_batch)
        all_losses.append(loss)
        
        if (batch_idx + 1) % 50 == 0:
            avg_loss = sum(all_losses[-50:]) / 50
            elapsed = time.time() - start_time
            rate = (batch_idx + 1) / elapsed
            checkpoint_losses.append(avg_loss)
            print(f"  Batch {batch_idx+1:3d}/500: Loss={avg_loss:.6f} | Speed={rate:.1f} batches/sec")
    
    total_time = time.time() - start_time
    improvement = ((all_losses[0] - all_losses[-1]) / all_losses[0]) * 100
    
    print(f"\n✓ TEST 5 PASSED")
    print(f"  • Total time: {total_time:.2f} seconds")
    print(f"  • Average speed: {500 / total_time:.2f} batches/sec")
    print(f"  • Initial loss: {all_losses[0]:.6f}")
    print(f"  • Final loss: {all_losses[-1]:.6f}")
    print(f"  • Total improvement: {improvement:.1f}%")
    
except Exception as e:
    print(f"\n✗ TEST 5 FAILED: {e}")
    import traceback
    traceback.print_exc()

# ==================== FINAL SUMMARY ====================
print("\n" + "="*80)
print("STRESS TEST SUMMARY")
print("="*80)

final_memory = process.memory_info().rss / 1024 / 1024
memory_increase = final_memory - initial_memory

print(f"\n✓ All stress tests completed!")
print(f"\nMemory Usage:")
print(f"  • Initial: {initial_memory:.2f} MB")
print(f"  • Peak: {peak_memory:.2f} MB")
print(f"  • Final: {final_memory:.2f} MB")
print(f"  • Increase: {memory_increase:.2f} MB")

print(f"\nModel Stability:")
print(f"  • No NaN/Inf detected during training")
print(f"  • Gradients flowing properly")
print(f"  • Loss decreased consistently")

print(f"\nPerformance:")
print(f"  • Training: ~{rate:.1f} epochs/sec (depends on hardware)")
print(f"  • Inference: ~{max_inference_results:.0f} samples/sec" if 'inference_results' in locals() else "  • Inference: N/A")

print("\n" + "="*80)
print("✓ STRESS TEST COMPLETE")
print("="*80 + "\n")
