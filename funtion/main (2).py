import os


def process_with_incrementing_prefix(original_file_path, start_number):
    try:
        # 读取原文件内容
        with open(original_file_path, 'r', encoding='utf-8') as file:
            lines = file.readlines()

        # 处理每一行：递增的数字前缀 + tab + 原内容
        new_lines = []
        current_number = start_number
        for line in lines:
            # 去除每行前后的空白字符（包括换行符），再添加自定义换行
            processed_line = f"{current_number}\t{line.strip()}\n"
            new_lines.append(processed_line)
            current_number += 1  # 数字递增

        # 生成新文件路径（在原文件名后加"_processed"）
        file_dir, file_name = os.path.split(original_file_path)
        name, ext = os.path.splitext(file_name)
        new_file_name = f"{name}_processed{ext}"
        new_file_path = os.path.join(file_dir, new_file_name)

        # 将处理后的内容写入新文件
        with open(new_file_path, 'w', encoding='utf-8') as new_file:
            new_file.writelines(new_lines)

        print(f"处理完成！共处理 {len(lines)} 行")
        print(f"新文件已保存至：{new_file_path}")
        print(f"起始编号：{start_number}")
        print(f"结束编号：{current_number - 1}")  # 减1是因为最后一次循环加1后未使用

    except FileNotFoundError:
        print(f"错误：找不到原文件，请检查路径 -> {original_file_path}")
    except PermissionError:
        print(f"错误：没有权限读写文件，请检查文件权限")
    except Exception as e:
        print(f"处理时发生错误：{str(e)}")


# 使用示例
if __name__ == "__main__":
    # 原文件路径（请根据实际情况修改）
    original_file_path = r"C:\Users\a8199\日常笔记\批量加粉\料子大全\日本uid.txt"
    # 起始数字（从这个数字开始递增）
    start_number = 8110000000000

    # 调用函数处理并生成新文件
    process_with_incrementing_prefix(original_file_path, start_number)
