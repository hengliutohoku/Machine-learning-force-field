import numpy as np

# 例子用法
outcar_path = "OUTCAR"  # 替换为实际的OUTCAR文件路径

atomic_forces = []
read_forces = False  # 标志，指示是否要读取原子受力信息

with open(outcar_path, 'r') as outcar:
    lines = outcar.readlines()

# 从后往前遍历文件中的每一行
for i in range(len(lines) - 1, -1, -1):
    line = lines[i].strip()  # 去除行尾的换行符和空格
    if "total drift" in line:
        read_forces = True
        last_position_force_index = i  # 记录最后一个 "TOTAL-FORCE" 的位置
        continue
    elif "TOTAL-FORCE" in line and read_forces:
        break  # 在 "total drift" 行之后停止读取

    # 如果正在读取受力信息，将每一行的数据添加到列表中
    elif read_forces:
        # 检查原子受力信息是否为空
        atomic_force_info = [float(val) for val in line.split()[3:]]
        if atomic_force_info:
            atomic_forces.append(atomic_force_info)

# 打印或使用 atomic_forces
print("Atomic Forces:", atomic_forces)
# atomic_forces

# 计算每个向量的模
vector_magnitudes = np.linalg.norm(atomic_forces, axis=1)

# 打印每个向量的模
print("Vector Magnitudes:", vector_magnitudes)

# 打印平均受力
average_forces_ave = np.mean(vector_magnitudes, axis=0)
print("Average Forces per atom:", average_forces_ave)
