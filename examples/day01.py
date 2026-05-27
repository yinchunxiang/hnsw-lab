import hnswlib, numpy as np
dim, num = 16, 10000
# np.random.random 默认生成的是 float64
data = np.float32(np.random.random((num, dim)))
# space='l2' 表示用欧氏距离
idx = hnswlib.Index(space='l2', dim=dim)

# max_elements=num 表示最多放 10000 个向量
# M=16 控制图中每个点的连接数量，越大通常召回更好但更占内存
idx.init_index(max_elements=num, ef_construction=200, M=16)

idx.add_items(data)
idx.set_ef(50)
print(data[:5])  # 打印前 5 个向量
# 用前 5 个向量作为查询向量，每个查询找最近的 5 个向量。
labels, dist = idx.knn_query(data[:5], k=5)
print(labels)  # 每行第一个应是自己
