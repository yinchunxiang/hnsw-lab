* 从 macos 环境改到 linux 环境 *

编译 hnswlib

```
cmake -S . -B build -DHNSWLIB_EXAMPLES=ON
cmake --build build --target example_search
./build/example_search
```

