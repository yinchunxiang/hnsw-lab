* 从 macos 环境改到 linux 环境 *

1. 编译 hnswlib


cmake 编译
```
cmake -S . -B build -DHNSWLIB_EXAMPLES=ON
cmake --build build --target example_search
./build/example_search
```


g++ 直接编译
```
g++ -g -O0 -std=c++14 -I. examples/cpp/example_search.cpp -o example_search
```


2. perf 执行
```
perf stat ls

```

具体用法： perf stat <要运行的命令>
正常执行一次 ls，同时让 Linux 的 perf 统计这次执行过程中的性能指标，比如：
task-clock
context-switches
page-faults
cycles
instructions
branches
branch-misses
seconds time elapsed
