import numpy as np

# --- 设置随机种子 ---
# 通过设置一个固定的种子（例如 0），我们可以确保每次运行代码时
# 生成的随机数序列都是相同的。
np.random.seed(0)

# --- 生成第一部分 ---
# 生成15个以87为均值，标准差为3的随机数。
part1 = np.random.normal(loc=87, scale=3, size=15)

# --- 生成第二部分 ---
# 生成5个以45为均值，标准差为3的随机数。
part2 = np.random.normal(loc=45, scale=3, size=5)

# --- 合并数组 ---
# 将两部分数组连接成一个1行20列的数组
final_array = np.concatenate((part1, part2))

# --- 打印结果 ---

print(final_array)
print("-" * 30) # 分隔符

