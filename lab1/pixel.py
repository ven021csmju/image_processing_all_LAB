import numpy as np
import matplotlib.pyplot as plt
from PIL import Image

# อ่านภาพ
im_rgb = np.array(
    Image.open("images/astronaut.png").convert("RGB")
)

# สร้างหน้าต่างแสดงภาพ 8 ภาพ (2 แถว 4 คอลัมน์)
fig, axes = plt.subplots(2, 4, figsize=(16, 8))

for bits in range(1, 9):

    # คำนวณจำนวนระดับสี
    levels = 2 ** bits

    # คำนวณช่วงค่าของแต่ละระดับ
    step = 256 // levels

    # ลด Bit Depth
    im_low = (im_rgb // step) * step

    # หาตำแหน่งแสดงภาพ
    ax = axes.flat[bits - 1]

    # แสดงภาพ
    ax.imshow(im_low)

    # ตั้งชื่อภาพ
    ax.set_title(f"{bits} Bit ({levels} Levels)")

    # ซ่อนแกน
    ax.axis("off")

plt.tight_layout()
plt.show()
