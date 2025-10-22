#!/usr/bin/env python3
"""简化的可视化脚本"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import json
import os

def plot_heatmap(positions, L):
    """粒子分布热力图"""
    grid = np.zeros((L, L), dtype=np.int32)
    for x, y in positions:
        grid[x, y] += 1
    
    plt.figure(figsize=(12, 10))
    grid_log = np.log10(grid + 1)
    
    im = plt.imshow(grid_log, cmap='hot', interpolation='nearest', origin='lower')
    plt.colorbar(im, label='log₁₀(Count + 1)')
    
    # 标记中心区域
    center_min, center_max = L // 4, 3 * L // 4
    rect = Rectangle((center_min-0.5, center_min-0.5),
                     center_max - center_min, center_max - center_min,
                     fill=False, edgecolor='cyan', linewidth=3, linestyle='--')
    plt.gca().add_patch(rect)
    
    plt.title(f'Particle Distribution Heatmap (L={L}, N={len(positions)})',
              fontsize=15, fontweight='bold')
    plt.xlabel('X Position', fontsize=13)
    plt.ylabel('Y Position', fontsize=13)
    plt.tight_layout()
    plt.savefig('heatmap.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: heatmap.png")
    plt.close()

def plot_distribution(positions, L):
    """分布统计图"""
    fig, axes = plt.subplots(2, 2, figsize=(14, 12))
    center_min, center_max = L // 4, 3 * L // 4
    
    # X分布
    axes[0, 0].hist(positions[:, 0], bins=50, color='steelblue', alpha=0.7, edgecolor='black')
    axes[0, 0].axvline(center_min, color='red', linestyle='--', linewidth=2)
    axes[0, 0].axvline(center_max, color='red', linestyle='--', linewidth=2)
    axes[0, 0].set_title('X Coordinate Distribution', fontweight='bold')
    axes[0, 0].set_xlabel('X Position')
    axes[0, 0].set_ylabel('Frequency')
    axes[0, 0].grid(True, alpha=0.3)
    
    # Y分布
    axes[0, 1].hist(positions[:, 1], bins=50, color='coral', alpha=0.7, edgecolor='black')
    axes[0, 1].axvline(center_min, color='red', linestyle='--', linewidth=2)
    axes[0, 1].axvline(center_max, color='red', linestyle='--', linewidth=2)
    axes[0, 1].set_title('Y Coordinate Distribution', fontweight='bold')
    axes[0, 1].set_xlabel('Y Position')
    axes[0, 1].set_ylabel('Frequency')
    axes[0, 1].grid(True, alpha=0.3)
    
    # 距离分布
    center = L / 2
    distances = np.sqrt((positions[:, 0] - center)**2 + (positions[:, 1] - center)**2)
    axes[1, 0].hist(distances, bins=60, color='green', alpha=0.7, edgecolor='black')
    axes[1, 0].set_title('Distance from Center', fontweight='bold')
    axes[1, 0].set_xlabel('Distance')
    axes[1, 0].set_ylabel('Frequency')
    axes[1, 0].grid(True, alpha=0.3)
    
    # 区域饼图
    in_center_x = (positions[:, 0] >= center_min) & (positions[:, 0] < center_max)
    in_center_y = (positions[:, 1] >= center_min) & (positions[:, 1] < center_max)
    in_center = np.sum(in_center_x & in_center_y)
    outside = len(positions) - in_center
    
    axes[1, 1].pie([in_center, outside], labels=['Center', 'Outside'],
                   autopct='%1.1f%%', colors=['#ff9999', '#66b3ff'],
                   explode=(0.1, 0), shadow=True, startangle=90)
    axes[1, 1].set_title('Position Distribution', fontweight='bold')
    
    plt.suptitle('Distribution Analysis', fontsize=16, fontweight='bold')
    plt.tight_layout()
    plt.savefig('distribution_analysis.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: distribution_analysis.png")
    plt.close()

def plot_benchmark():
    """从JSON绘制性能对比"""
    if not os.path.exists('benchmark_results.json'):
        print("⚠ benchmark_results.json not found, skipping performance plot")
        return
    
    with open('benchmark_results.json', 'r') as f:
        results = json.load(f)
    
    methods = list(results.keys())
    times = [results[m]['time'] for m in methods]
    baseline_time = results['Baseline']['time']
    speedups = [baseline_time / t for t in times]
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    colors = ['#d62728', '#2ca02c', '#1f77b4']
    
    bars1 = ax1.bar(methods, times, color=colors, alpha=0.8, edgecolor='black', linewidth=2)
    for bar, t in zip(bars1, times):
        ax1.text(bar.get_x() + bar.get_width()/2., bar.get_height(),
                f'{t:.2f}s', ha='center', va='bottom', fontsize=12, fontweight='bold')
    ax1.set_ylabel('Time (seconds)', fontsize=13, fontweight='bold')
    ax1.set_title('Execution Time', fontsize=14, fontweight='bold')
    ax1.grid(True, axis='y', alpha=0.3)
    
    bars2 = ax2.bar(methods, speedups, color=colors, alpha=0.8, edgecolor='black', linewidth=2)
    for bar, s in zip(bars2, speedups):
        ax2.text(bar.get_x() + bar.get_width()/2., bar.get_height(),
                f'{s:.1f}×', ha='center', va='bottom', fontsize=12, fontweight='bold')
    ax2.axhline(y=1, color='red', linestyle='--', linewidth=2, alpha=0.5)
    ax2.set_ylabel('Speedup', fontsize=13, fontweight='bold')
    ax2.set_title('Performance Speedup', fontsize=14, fontweight='bold')
    ax2.grid(True, axis='y', alpha=0.3)
    
    plt.suptitle('Performance Comparison', fontsize=16, fontweight='bold')
    plt.tight_layout()
    plt.savefig('performance_comparison.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: performance_comparison.png")
    plt.close()

def main():
    print("=" * 70)
    print("VISUALIZATION GENERATOR")
    print("=" * 70)
    
    # 检查numpy数据文件
    if os.path.exists('particles_final.npy'):
        print("\n[1/3] Generating heatmap...")
        positions = np.load('particles_final.npy')
        L = 512
        plot_heatmap(positions, L)
        
        print("\n[2/3] Generating distribution analysis...")
        plot_distribution(positions, L)
    else:
        print("\n⚠ particles_final.npy not found!")
        print("Please run one of your simulate scripts first")
    
    print("\n[3/3] Generating performance comparison...")
    plot_benchmark()
    
    print("\n" + "=" * 70)
    print("✓ DONE!")
    print("=" * 70)

if __name__ == "__main__":
    main()
