"""
Adaptive LSB Round-Trip Test
=============================
Tests both fixed and adaptive LSB modes:
1. Fixed mode: embed → extract, verify lossless recovery
2. Adaptive mode: embed → extract, verify lossless recovery  
3. Compare SNR between fixed and adaptive
4. Measure capacity reduction from adaptive mode
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'backend'))

import numpy as np
from stego_core import lsb_embed, lsb_extract, _compute_tier_map

def generate_realistic_audio(duration_s=5, sr=44100):
    """Generate audio with mixed quiet and loud sections."""
    t = np.arange(int(sr * duration_s)) / sr
    
    # Build an amplitude envelope: quiet → loud → quiet → loud
    envelope = np.ones_like(t)
    envelope[int(0.0*sr):int(1.0*sr)] = 0.02   # Very quiet (near silence)
    envelope[int(1.0*sr):int(2.5*sr)] = 0.5     # Moderate (speech-like)
    envelope[int(2.5*sr):int(3.5*sr)] = 0.01    # Near-silence again
    envelope[int(3.5*sr):int(5.0*sr)] = 0.9     # Loud (music/bass)
    
    audio = envelope * np.sin(2 * np.pi * 440 * t)
    audio += 0.1 * envelope * np.random.randn(len(t))  # Add some noise texture
    
    audio_int16 = np.clip(audio * 32767, -32768, 32767).astype(np.int16)
    return audio_int16


def test_fixed_mode():
    print("=" * 60)
    print("TEST 1: Fixed LSB (Legacy Mode)")
    print("=" * 60)
    
    audio = generate_realistic_audio()
    payload = b"Hello, this is a test payload for fixed LSB mode!" * 20
    
    stego, snr = lsb_embed(audio, payload, key="test_key", adaptive=False)
    extracted = lsb_extract(stego, key="test_key")
    
    if extracted == payload:
        print(f"  ✓ PASS: Lossless round-trip recovery ({len(payload)} bytes)")
    else:
        print(f"  ✗ FAIL: Data mismatch!")
        return False
    
    print(f"  SNR: {snr:.2f} dB")
    return True


def test_adaptive_mode():
    print()
    print("=" * 60)
    print("TEST 2: Adaptive LSB (3-Tier Energy-Based)")
    print("=" * 60)
    
    audio = generate_realistic_audio()
    payload = b"Hello, this is a test payload for adaptive LSB mode!" * 10
    
    stego, snr = lsb_embed(audio, payload, key="test_key", adaptive=True)
    extracted = lsb_extract(stego, key="test_key")
    
    if extracted == payload:
        print(f"  ✓ PASS: Lossless round-trip recovery ({len(payload)} bytes)")
    else:
        print(f"  ✗ FAIL: Data mismatch!")
        if extracted is not None:
            print(f"    Expected {len(payload)} bytes, got {len(extracted)} bytes")
            # Show first divergence
            for i in range(min(len(payload), len(extracted))):
                if payload[i] != extracted[i]:
                    print(f"    First mismatch at byte {i}: expected {payload[i]:#x}, got {extracted[i]:#x}")
                    break
        else:
            print(f"    Extraction returned None (magic byte not found)")
        return False
    
    print(f"  SNR: {snr:.2f} dB")
    return True


def test_snr_comparison():
    print()
    print("=" * 60)
    print("TEST 3: SNR Comparison (Fixed vs. Adaptive)")
    print("=" * 60)
    
    audio = generate_realistic_audio(duration_s=10)
    payload = b"X" * 5000  # ~5KB payload
    
    _, snr_fixed = lsb_embed(audio, payload, key="test_key", adaptive=False)
    _, snr_adaptive = lsb_embed(audio, payload, key="test_key", adaptive=True)
    
    print(f"  Fixed 4-bit SNR:    {snr_fixed:.2f} dB")
    print(f"  Adaptive SNR:       {snr_adaptive:.2f} dB")
    print(f"  SNR improvement:    +{snr_adaptive - snr_fixed:.2f} dB")
    return True


def test_capacity_analysis():
    print()
    print("=" * 60)
    print("TEST 4: Capacity Analysis (Fixed vs. Adaptive)")
    print("=" * 60)
    
    audio = generate_realistic_audio(duration_s=30)
    samples = audio.flatten().astype(np.int32)
    
    fixed_capacity_bits = len(samples) * 4
    fixed_capacity_bytes = fixed_capacity_bits // 8
    
    tier_map = _compute_tier_map(samples)
    adaptive_capacity_bits = int(np.sum(tier_map))
    adaptive_capacity_bytes = adaptive_capacity_bits // 8
    
    # Tier distribution
    tier0 = np.sum(tier_map == 0)
    tier2 = np.sum(tier_map == 2)
    tier4 = np.sum(tier_map == 4)
    total = len(tier_map)
    
    print(f"  Audio: {len(samples)} samples ({len(samples)/44100:.1f}s)")
    print()
    print(f"  Fixed capacity:     {fixed_capacity_bytes:>10,} bytes ({fixed_capacity_bytes/1024:.1f} KB)")
    print(f"  Adaptive capacity:  {adaptive_capacity_bytes:>10,} bytes ({adaptive_capacity_bytes/1024:.1f} KB)")
    print(f"  Capacity reduction: {(1 - adaptive_capacity_bytes/fixed_capacity_bytes)*100:.1f}%")
    print()
    print(f"  Tier distribution:")
    print(f"    Tier 0 (0 bits, silence):  {tier0:>8,} samples ({tier0/total*100:.1f}%)")
    print(f"    Tier 2 (2 bits, moderate): {tier2:>8,} samples ({tier2/total*100:.1f}%)")
    print(f"    Tier 4 (4 bits, loud):     {tier4:>8,} samples ({tier4/total*100:.1f}%)")
    return True


if __name__ == '__main__':
    print("ADAPTIVE LSB ROUND-TRIP TEST SUITE")
    print("-" * 60)
    
    results = []
    results.append(("Fixed Mode", test_fixed_mode()))
    results.append(("Adaptive Mode", test_adaptive_mode()))
    results.append(("SNR Comparison", test_snr_comparison()))
    results.append(("Capacity Analysis", test_capacity_analysis()))
    
    print()
    print("=" * 60)
    print("SUMMARY")
    print("=" * 60)
    for name, passed in results:
        status = "✓ PASS" if passed else "✗ FAIL"
        print(f"  {status}: {name}")
    
    all_passed = all(p for _, p in results)
    print()
    print(f"Overall: {'ALL TESTS PASSED' if all_passed else 'SOME TESTS FAILED'}")
    sys.exit(0 if all_passed else 1)
