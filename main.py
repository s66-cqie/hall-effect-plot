import csv
from pathlib import Path

import matplotlib.pyplot as plt

# 设置中文字体（兼容 Windows）
plt.rcParams["font.sans-serif"] = ["SimHei", "Microsoft YaHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

data_dir = Path(__file__).parent / "data"


def read_csv(filename: str) -> tuple[list[float], list[float], str, str]:
    """读取 CSV 文件，返回 x, y 数据和列名"""
    with open(data_dir / filename, newline="") as f:
        reader = csv.reader(f)
        header = next(reader)
        xs, ys = [], []
        for row in reader:
            if row:
                xs.append(float(row[0]))
                ys.append(float(row[1]))
    return xs, ys, header[0], header[1]


# 读取数据
im_x, im_y, im_xlabel, im_ylabel = read_csv("1.csv")  # I_M, V_H
is_x, is_y, is_xlabel, is_ylabel = read_csv("2.csv")  # I_S, V_H
b_x, b_y, b_xlabel, b_ylabel = read_csv("3.csv")  # x, B

# 创建图表：3行1列，A4纸比例（210mm×297mm ≈ 8.27×11.69 inch）
fig, axes = plt.subplots(3, 1, figsize=(8.27, 11.69))
fig.suptitle("霍尔效应实验数据", fontsize=14, fontweight="bold")

# 子图1: V_H - I_M
ax1 = axes[0]
ax1.plot(im_y, im_x, "o-", color="steelblue", markersize=5, linewidth=1.5)
ax1.set_xlabel(f"${im_ylabel}$ (mV)", fontsize=11)
ax1.set_ylabel(f"${im_xlabel}$ (mV)", fontsize=11)
ax1.set_title(f"${im_ylabel}-{im_xlabel}$ 关系曲线", fontsize=12)
ax1.grid(True, alpha=0.3)

# 子图2: V_H - I_S
ax2 = axes[1]
ax2.plot(is_y, is_x, "s-", color="darkorange", markersize=5, linewidth=1.5)
ax2.set_xlabel(f"${is_ylabel}$ (mV)", fontsize=11)
ax2.set_ylabel(f"${is_xlabel}$ (mV)", fontsize=11)
ax2.set_title(f"${is_ylabel}-{is_xlabel}$ 关系曲线", fontsize=12)
ax2.grid(True, alpha=0.3)

# 子图3: B - x
ax3 = axes[2]
ax3.plot(b_x, b_y, "^-", color="seagreen", markersize=5, linewidth=1.5)
ax3.set_xlabel(f"${b_xlabel}$ (mm)", fontsize=11)
ax3.set_ylabel(f"${b_ylabel}$ (mT)", fontsize=11)
ax3.set_title(f"${b_ylabel}-{b_xlabel}$ 分布曲线", fontsize=12)
ax3.grid(True, alpha=0.3)

plt.tight_layout()

# 输出目录
output_dir = Path(__file__).parent / "output"
output_dir.mkdir(exist_ok=True)

# 保存为 PNG
png_path = output_dir / "output.png"
fig.savefig(png_path, dpi=200)
print(f"PNG 已保存: {png_path}")

# 保存为 PDF
pdf_path = output_dir / "output.pdf"
fig.savefig(pdf_path)
print(f"PDF 已保存: {pdf_path}")

plt.close()
