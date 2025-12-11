# LogTracer

一个简单的日志追踪工具库，提供日志解析、格式化和分析功能。

## Features

- 日志行解析（parse_log_line）- 将日志行解析为结构化数据
- 时间戳格式化（format_timestamp）- 转换时间戳格式
- 日志级别提取（extract_level）- 从日志中提取级别
- 按级别过滤（filter_by_level）- 按日志级别过滤
- 级别统计（count_by_level）- 统计各级别日志数量
- 关键词搜索（search_logs）- 在日志中搜索关键词

## Installation

```bash
git clone https://github.com/mcpmark-test-xjtu/LogTracer.git
cd LogTracer
pip install -e .
```

## Usage

### 解析日志行

```python
from logtracer import parse_log_line

line = "2024-01-01 10:00:00 ERROR Connection failed"
result = parse_log_line(line)
print(result)  # {'timestamp': '...', 'level': 'ERROR', 'message': '...'}
```

### 统计日志级别

```python
from logtracer import count_by_level

logs = [
    "2024-01-01 10:00:00 INFO Started",
    "2024-01-01 10:00:01 ERROR Failed",
    "2024-01-01 10:00:02 INFO Completed"
]
counts = count_by_level(logs)
print(counts)  # {'INFO': 2, 'ERROR': 1}
```

### 搜索日志

```python
from logtracer import search_logs

logs = ["Error in module A", "Info: success", "Error in module B"]
errors = search_logs(logs, "error", case_sensitive=False)
print(errors)  # ['Error in module A', 'Error in module B']
```

## Contributing

欢迎贡献！请查看 [CONTRIBUTING.md](CONTRIBUTING.md) 了解详情。

## License

MIT License - 详见 [LICENSE](LICENSE) 文件


## Commit
commit 2
