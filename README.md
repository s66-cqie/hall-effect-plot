# 霍尔效应实验数据处理

自动读取 `data/` 文件夹中的 CSV 数据，生成三张纵向排列的图表（PNG + PDF）。

## 数据准备

在 `data/` 文件夹中放入三个 CSV 文件：

| 文件 | 内容 | 列名 |
|------|------|------|
| `1.csv` | $V_H$ - $I_M$ 数据 | `V_H`, `I_M` |
| `2.csv` | $V_H$ - $I_S$ 数据 | `V_H`, `I_S` |
| `3.csv` | $B$ - $x$ 数据 | `x`, `B` |

> CSV 第一行为表头，之后每行为一组数据，逗号分隔。

## 使用方法

本项目使用 [uv](https://docs.astral.sh/uv/) 管理依赖。

```bash
# 1. 安装依赖
uv sync

# 2. 运行脚本
uv run python main.py
```

运行后，图表将输出到 `output/` 文件夹：

- `output/output.png` — A4 比例高清图片
- `output/output.pdf` — A4 比例 PDF

## 项目结构

```
.
├── data/
│   ├── 1.csv          # V_H - I_M 实验数据
│   ├── 2.csv          # V_H - I_S 实验数据
│   └── 3.csv          # x - B 实验数据
├── main.py            # 绘图脚本
├── pyproject.toml     # 项目配置
└── output/            # 生成的图表（自动创建）
    ├── output.png
    └── output.pdf
```
