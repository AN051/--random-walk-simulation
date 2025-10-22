#!/usr/bin/env python3
"""简单的性能对比脚本"""
import subprocess
import time
import json
import matplotlib.pyplot as plt

def run_command(cmd):
    """运行命令并计时"""
    start = time.time()
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    elapsed = time.time() - start
    return result.stdout, elapsed

def parse_output(output):
    """解析输出获取dwell ratio"""
    for line in output.split('\n'):
        if 'Average dwell ratio:' in line:
            ratio = float(line.split(':')[1].strip())
            return ratio
    return None

def main():
    L, N, T = 512, 100000, 1000
    
    tests = [
        ('Baseline', 'python3 simulate_baseline.py 512 100000 1000'),
        ('NumPy', 'python3 simulate_numpy.py 512 100000 1000'),
        ('Numba', 'python3 simulate_numba.py 512 100000 1000'),
    ]
    
    results = {}
    
    print("=" * 70)
    print("PERFORMANCE BENCHMARK")
    print("=" * 70)
    
    for name, cmd in tests:
        print(f"\n[{name}] Running...")
        try:
            output, elapsed = run_command(cmd)
            ratio = parse_output(output)
            results[name] = {'time': elapsed, 'dwell_ratio': ratio}
            print(f"  ✓ Time: {elapsed:.2f}s")
            print(f"  ✓ Dwell Ratio: {ratio:.4f}")
        except Exception as e:
            print(f"  ✗ Error: {e}")
    
    # 保存结果
    with open('benchmark_results.json', 'w') as f:
        json.dump(results, f, indent=2)
    
    # 绘制对比图
    methods = list(results.keys())
    times = [results[m]['time'] for m in methods]
    baseline_time = results['Baseline']['time']
    speedups = [baseline_time / t for t in times]
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    colors = ['#d62728', '#2ca02c', '#1f77b4']
    
    # 运行时间
    bars1 = ax1.bar(methods, times, color=colors, alpha=0.8, edgecolor='black', linewidth=2)
    for bar, t in zip(bars1, times):
        ax1.text(bar.get_x() + bar.get_width()/2., bar.get_height(),
                f'{t:.2f}s', ha='center', va='bottom', fontsize=12, fontweight='bold')
    ax1.set_ylabel('Time (seconds)', fontsize=13, fontweight='bold')
    ax1.set_title('Execution Time', fontsize=14, fontweight='bold')
    ax1.grid(True, axis='y', alpha=0.3)
    
    # 加速比
    bars2 = ax2.bar(methods, speedups, color=colors, alpha=0.8, edgecolor='black', linewidth=2)
    for bar, s in zip(bars2, speedups):
        ax2.text(bar.get_x() + bar.get_width()/2., bar.get_height(),
                f'{s:.1f}×', ha='center', va='bottom', fontsize=12, fontweight='bold')
    ax2.axhline(y=1, color='red', linestyle='--', linewidth=2, alpha=0.5)
    ax2.set_ylabel('Speedup', fontsize=13, fontweight='bold')
    ax2.set_title('Performance Speedup', fontsize=14, fontweight='bold')
    ax2.grid(True, axis='y', alpha=0.3)
    
    plt.suptitle(f'Performance Comparison (L={L}, N={N}, T={T})', 
                 fontsize=16, fontweight='bold')
    plt.tight_layout()
    plt.savefig('benchmark_results.png', dpi=300, bbox_inches='tight')
    print(f"\n✓ Saved: benchmark_results.png")
    plt.close()
    
    # 打印摘要
    print("\n" + "=" * 70)
    print("SUMMARY")
    print("=" * 70)
    print(f"{'Method':<12} {'Time (s)':<12} {'Speedup':<12} {'Dwell Ratio':<12}")
    print("-" * 70)
    for m, s in zip(methods, speedups):
        print(f"{m:<12} {results[m]['time']:<12.2f} {s:<12.1f}x {results[m]['dwell_ratio']:<12.4f}")
    print("=" * 70)

if __name__ == "__main__":
    main()
