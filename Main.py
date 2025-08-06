import os
import tkinter as tk
from tkinter import filedialog
import random


def make_watermelon_effect():
    output_dir = 'output'
    os.makedirs(output_dir, exist_ok=True)

    root = tk.Tk()
    root.withdraw()
    file_path = filedialog.askopenfilename(
        title="选择要恶搞的MP4文件",
        filetypes=[("MP4 files", "*.mp4"), ("All files", "*.*")]
    )

    if not file_path:
        print("没有选择文件，操作取消。")
        return

    output_path = os.path.join(output_dir, "watermelon_output.mp4")

    try:
        file_size = os.path.getsize(file_path)
        chunk_size = 4096  # 每块 4KB（常见磁盘块大小）

        with open(file_path, 'rb') as infile, open(output_path, 'wb') as outfile:
            buffer = b''
            corruption_chance = 0.15  # 每个块有 15% 概率被破坏
            position = 0

            while True:
                chunk = infile.read(chunk_size)
                if not chunk:
                    break

                # 累积数据到缓冲区
                buffer += chunk

                # 每次处理一个 chunk_size 的数据
                while len(buffer) >= chunk_size:
                    data = buffer[:chunk_size]
                    buffer = buffer[chunk_size:]

                    # 决定是否破坏这个块
                    if random.random() < corruption_chance:
                        # 只在块中间区域破坏几个字节，避免开头/结尾
                        ba = bytearray(data)
                        start = min(100, len(ba) - 5)
                        end = len(ba) - 10
                        if end > start:
                            pos = random.randint(start, end)
                            # 破坏 1-5 个字节，随机设为 0 或 255，模拟信号丢失
                            for _ in range(random.randint(1, 3)):
                                if pos + _ < len(ba):
                                    ba[pos + _] = random.choice([0x00, 0xFF])
                            data = bytes(ba)

                    outfile.write(data)
                    position += chunk_size

            # 写入剩余缓冲（如果有）
            if buffer:
                outfile.write(buffer)

        print(f"文件已保存：{output_path}")

    except Exception as e:
        print(f"❌ 处理失败: {e}")


if __name__ == "__main__":
    make_watermelon_effect()
