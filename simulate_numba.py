import numpy as np
from numba import jit
import time
import sys

@jit(nopython=True)
def do_simulation(L, N, T, dirs):
    # 初始化
    pos = np.random.randint(0, L, (N, 2))
    
    min_center = L // 4
    max_center = 3 * L // 4
    
    count = 0
    
    for step in range(T):
        for i in range(N):
            d = dirs[step, i]
            
            # 移动
            if d == 0:  # 上
                pos[i, 1] = (pos[i, 1] + 1) % L
            elif d == 1:  # 下
                pos[i, 1] = (pos[i, 1] - 1) % L
            elif d == 2:  # 左
                pos[i, 0] = (pos[i, 0] - 1) % L
            else:  # 右
                pos[i, 0] = (pos[i, 0] + 1) % L
            
            # 判断
            x = pos[i, 0]
            y = pos[i, 1]
            if min_center <= x < max_center and min_center <= y < max_center:
                count += 1
    
    return count, pos

def run_simulation(L, N, T):
    start = time.time()
    
    # 提前生成随机数
    dirs = np.random.randint(0, 4, (T, N))
    
    count, final_pos = do_simulation(L, N, T, dirs)
    
    end = time.time()
    ratio = count / (N * T)
    
    return ratio, end - start, final_pos

if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("用法: python simulate_numba.py <L> <N> <T>")
        sys.exit(1)
    
    L = int(sys.argv[1])
    N = int(sys.argv[2])
    T = int(sys.argv[3])
    
    print(f"开始模拟: L={L}, N={N}, T={T}")
    
    ratio, total_time, final_pos = run_simulation(L, N, T)
    
    print(f"Average dwell ratio: {ratio:.4f}")
    print(f"Simulation time: {total_time:.2f}s")
    
    np.save('particles_final.npy', final_pos)
