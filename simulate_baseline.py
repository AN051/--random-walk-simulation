import random
import time
import sys

def run_simulation(L, N, T):
    start = time.time()
    
    # 初始化粒子
    particles = []
    for i in range(N):
        x = random.randint(0, L-1)
        y = random.randint(0, L-1)
        particles.append([x, y])
    
    # 中心区域
    min_val = L // 4
    max_val = 3 * L // 4
    
    count = 0  # 在中心的总次数
    
    # 开始模拟
    for step in range(T):
        for i in range(N):
            # 随机选方向 0上1下2左3右
            direction = random.randint(0, 3)
            
            if direction == 0:  # 上
                particles[i][1] = (particles[i][1] + 1) % L
            elif direction == 1:  # 下
                particles[i][1] = (particles[i][1] - 1) % L
            elif direction == 2:  # 左
                particles[i][0] = (particles[i][0] - 1) % L
            else:  # 右
                particles[i][0] = (particles[i][0] + 1) % L
            
            # 判断是否在中心
            x = particles[i][0]
            y = particles[i][1]
            if min_val <= x < max_val and min_val <= y < max_val:
                count += 1
    
    end = time.time()
    ratio = count / (N * T)
    
    return ratio, end - start

if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("用法: python simulate_baseline.py <L> <N> <T>")
        sys.exit(1)
    
    L = int(sys.argv[1])
    N = int(sys.argv[2])
    T = int(sys.argv[3])
    
    print(f"开始模拟: L={L}, N={N}, T={T}")
    
    ratio, total_time = run_simulation(L, N, T)
    
    print(f"Average dwell ratio: {ratio:.4f}")
    print(f"Simulation time: {total_time:.2f}s")
