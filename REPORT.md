# 随机游走模拟实验报告

姓名：安奕轩  
学号：8802125038  
日期：2025.10.22

## 实验内容

在512x512的网格上模拟10万个粒子做1000步随机游走，统计它们在中心区域的停留时间比例。

中心区域定义为 x和y都在 [128, 384) 范围内。

## 环境配置

用的是WSL2上的Ubuntu 22.04，Python版本是3.10。

装了numpy、matplotlib和numba这几个库。

## 实现

### 基线版本

第一版就是按要求写的纯Python实现。用列表存粒子坐标，然后两层循环，外层循环1000步，内层循环10万个粒子。

跑出来用了28.14秒，dwell ratio是0.2527。

### NumPy版本

第二版用NumPy重写了。主要变化：
- 把列表改成了NumPy数组
- 内层循环去掉了，改成一次性处理所有粒子
- 随机数也改成批量生成

这版快多了，1.37秒，dwell ratio是0.2485。

### Numba版本

第三版试了一下numba的JIT编译。在模拟函数上加了@jit装饰器。

2.01秒，dwell ratio是0.2505。比NumPy慢了点。

## 性能数据

实现方式 | 时间 | 相对baseline | dwell ratio
---|---|---|---
Baseline | 28.14s | 1x | 0.2527
NumPy | 1.37s | 20.5x | 0.2485
Numba | 2.01s | 14x | 0.2505

性能对比图：

![](benchmark_results.png)

## 正确性

中心区域占整个网格的1/4，所以理论上粒子应该有25%的时间在中心。

三个版本跑出来都在0.248到0.253之间，和0.25比较接近。

## 可视化

画了粒子最终分布的热力图：

![](heatmap.png)

还有统计分析图：

![](distribution_analysis.png)

从图上看分布比较均匀，中心区域大概占25%左右。

## 碰到的问题

NumPy的向量化操作一开始不太会写。比如判断所有粒子是否在中心区域，用的是这样的语法：

    in_center = (positions[:, 0] >= 128) & (positions[:, 0] < 384)

这个试了几次才弄对。

Numba比较坑的是很多Python语法不支持，随机数生成只能在外面提前做好。

WSL里生成的图片要用explorer.exe .在Windows里打开才能看。

## 总结

NumPy优化效果最好，主要是向量化操作和批量处理。

## 运行方式

    python simulate_baseline.py 512 100000 1000
    python simulate_numpy.py 512 100000 1000
    python simulate_numba.py 512 100000 1000

输出格式：

    Average dwell ratio: 0.2485
    Simulation time: 1.37s

## 文件

- simulate_baseline.py
- simulate_numpy.py  
- simulate_numba.py
- benchmark.py
- visualize.py
- benchmark_results.png
- heatmap.png
- distribution_analysis.png

2025.10.22
