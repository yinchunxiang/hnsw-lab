在 github 创建项目, 然后 clone： `git@github.com:yinchunxiang/hnsw-lab.git`

初始化
``` shell
uv init .
uv add hnswlib faiss-cpu numpy scipy scikit-learn matplotlib jupyter h5py tqdm pandas
```


跑通脚本 `examples/day01.py`


CheckList
- [x] 上面脚本输出的每行第一个 label 是否等于查询自身的下标(0,1,2,3,4)?是 → 环境正确。
- [ ] 能否口头说清 M、ef_construction、ef 三个参数各自管什么?(暂时答不全没关系,Day 5 会过关)
  - [x] M 是每个向量节点的最大连接数
- [x] 三个仓库是否都已 clone 且能 ls 看到源码?