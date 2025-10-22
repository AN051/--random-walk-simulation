import numpy as np
import time
import sys

def run_simulation(L, N, T):
    start = time.time()
    
    # 初始化粒子位置，随机放在网格里
    pos = np.random.randint(0, L, size=(N, 2))
    
    # 中心区域的范围
    min_center = L // 4
    max_center = 3 * L // 4
    
    # 提前生成所有随机方向，0上1下2左3右
    dirs = np.random.randint(0, 4, size=(T, N))
    
    # 方向对应的位移
    move_map = np.array([[0, 1], [0, -1], [-1, 0], [1, 0]])
    
    count = 0  # 统计在中心的次数
    
    # 开始模拟
    for step in range(T):
        # 根据方向移动
        delta = move_map[dirs[step]]
        pos = pos + delta
        
        # 处理边界，超出就绕回来
        pos = pos % L
        
        # 判断哪些粒子在中心
        x_in = (pos[:, 0] >= min_center) & (pos[:, 0] < max_center)
        y_in = (pos[:, 1] >= min_center) & (pos[:, 1] < max_center)
        in_center = x_in & y_in
        
        count += np.sum(in_center)
    
    end = time.time()
    ratio = count / (N * T)
    
    return ratio, end - start, pos

if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("用法: python simulate_numpy.py <L> <N> <T>")
        sys.exit(1)
    
    L = int(sys.argv[1])
    N = int(sys.argv[2])
    T = int(sys.argv[3])
    
    print(f"开始模拟: L={L}, N={N}, T={T}")
    
    ratio, total_time, final_pos = run_simulation(L, N, T)
    
    print(f"Average dwell ratio: {ratio:.4f}")
    print(f"Simulation time: {total_time:.2f}s")
    
    # 保存最终位置
    np.save('particles_final.npy', final_pos)
