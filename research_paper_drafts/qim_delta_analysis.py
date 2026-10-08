"""
QIM Delta Empirical Analysis
=============================
Measures the maximum singular value drift (E_max) caused by PCM-16
integer truncation through the full DWT-SVD pipeline.

This provides the mathematical proof that Δ > 4·E_max for stable extraction.
"""
import numpy as np
import pywt
import sys

def measure_emax(audio_length=44100*10, sample_rate=44100, qim_delta=0.02):
    """
    Run the full forward+truncation+reverse pipeline and measure E_max.
    
    Returns dict with empirical measurements.
    """
    np.random.seed(42)
    
    # Generate diverse test audio profiles
    t = np.arange(audio_length) / sample_rate
    profiles = {
        'sine_440hz': 0.5 * np.sin(2 * np.pi * 440 * t),
        'speech_sim': 0.3 * np.sin(2 * np.pi * 200 * t) * np.sin(2 * np.pi * 3 * t),
        'loud_bass':  0.9 * np.sin(2 * np.pi * 80 * t),
        'quiet_ambient': 0.05 * np.random.randn(audio_length),
        'mixed_transient': (
            0.4 * np.sin(2 * np.pi * 440 * t) +
            0.2 * np.random.randn(audio_length) +
            0.3 * np.sin(2 * np.pi * 1000 * t) * (np.sin(2 * np.pi * 0.5 * t) > 0)
        ),
    }
    
    wavelet = 'haar'
    level = 2
    block_size = 4
    epb = block_size * block_size  # elements per block
    
    results = {}
    global_max_drift = 0.0
    all_drifts = []
    
    for name, audio_float in profiles.items():
        # Scale to int16 range
        audio_int16 = np.clip(audio_float * 32767, -32768, 32767).astype(np.int16)
        audio_f64 = audio_int16.astype(np.float64)
        
        # Forward DWT
        coeffs = pywt.wavedec(audio_f64, wavelet, level=level)
        approx = coeffs[0].copy()
        
        num_blocks = len(approx) // epb
        blocks = approx[:num_blocks * epb].reshape((num_blocks, block_size, block_size))
        
        drifts = []
        
        for idx in range(num_blocks):
            u, s, vh = np.linalg.svd(blocks[idx], full_matrices=False)
            s1_original = s[0]
            
            # Embed a bit via QIM (test both 0 and 1)
            for bit in [0, 1]:
                s_mod = s.copy()
                if bit == 0:
                    s_mod[0] = round(s1_original / qim_delta) * qim_delta
                else:
                    s_mod[0] = round((s1_original - qim_delta/2) / qim_delta) * qim_delta + qim_delta/2
                
                s1_embedded = s_mod[0]
                
                # Reconstruct block
                block_new = np.dot(u, np.dot(np.diag(s_mod), vh))
                blocks_temp = blocks.copy()
                blocks_temp[idx] = block_new
                
                # Rebuild approx and inverse DWT
                approx_temp = coeffs[0].copy()
                approx_temp[:num_blocks * epb] = blocks_temp.flatten()
                coeffs_temp = list(coeffs)
                coeffs_temp[0] = approx_temp
                
                reconstructed = pywt.waverec(coeffs_temp, wavelet)
                reconstructed = reconstructed[:len(audio_f64)]
                
                # PCM truncation (the critical step)
                pcm_int16 = np.clip(np.round(reconstructed), -32768, 32767).astype(np.int16)
                pcm_float = pcm_int16.astype(np.float64)
                
                # Reverse path: DWT -> SVD -> extract sigma_1
                coeffs_rx = pywt.wavedec(pcm_float, wavelet, level=level)
                approx_rx = coeffs_rx[0]
                blocks_rx = approx_rx[:num_blocks * epb].reshape((num_blocks, block_size, block_size))
                
                u_rx, s_rx, vh_rx = np.linalg.svd(blocks_rx[idx], full_matrices=False)
                s1_extracted = s_rx[0]
                
                drift = abs(s1_embedded - s1_extracted)
                drifts.append(drift)
                all_drifts.append(drift)
        
        max_drift = max(drifts)
        mean_drift = np.mean(drifts)
        global_max_drift = max(global_max_drift, max_drift)
        
        results[name] = {
            'max_drift': max_drift,
            'mean_drift': mean_drift,
            'num_blocks': num_blocks,
        }
        
        print(f"  Profile '{name}': E_max={max_drift:.8f}, E_mean={mean_drift:.8f}, blocks={num_blocks}")
    
    return {
        'profiles': results,
        'global_emax': global_max_drift,
        'min_delta_4x': 4.0 * global_max_drift,
        'min_delta_6x': 6.0 * global_max_drift,
        'current_delta': qim_delta,
        'all_drifts': np.array(all_drifts),
    }


if __name__ == '__main__':
    print("=" * 70)
    print("QIM DELTA EMPIRICAL ANALYSIS")
    print("Measuring PCM-16 truncation drift on sigma_1 through DWT-SVD pipeline")
    print("=" * 70)
    print()
    
    delta = 0.02
    print(f"Testing with current QIM_DELTA = {delta}")
    print(f"Audio length: 10 seconds @ 44100 Hz")
    print()
    
    r = measure_emax(qim_delta=delta)
    
    print()
    print("-" * 70)
    print("SUMMARY")
    print("-" * 70)
    print(f"  Global E_max (worst-case drift):  {r['global_emax']:.8f}")
    print(f"  Minimum safe Δ (4 × E_max):       {r['min_delta_4x']:.8f}")
    print(f"  Recommended Δ (6 × E_max):         {r['min_delta_6x']:.8f}")
    print(f"  Current Δ:                          {r['current_delta']}")
    print()
    
    margin = r['current_delta'] / 4.0
    if margin > r['global_emax']:
        print(f"  ✓ STABLE: Δ/4 = {margin:.8f} > E_max = {r['global_emax']:.8f}")
        print(f"    Safety margin: {margin / r['global_emax']:.1f}x")
        print(f"    The decision boundary is {margin / r['global_emax']:.1f}x wider than the worst-case drift.")
    else:
        print(f"  ✗ UNSTABLE: Δ/4 = {margin:.8f} ≤ E_max = {r['global_emax']:.8f}")
        print(f"    WARNING: Bit flips will occur. Increase Δ to at least {r['min_delta_6x']:.6f}")
    
    # Percentile analysis
    drifts = r['all_drifts']
    print()
    print("  Drift Distribution:")
    for pct in [50, 90, 95, 99, 99.9, 100]:
        val = np.percentile(drifts, pct)
        print(f"    P{pct:>5.1f}: {val:.8f}")
    
    print()
    print("=" * 70)
