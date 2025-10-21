import re
import os


def parse_and_process_fields(source_file_path, target_dir, output_filename):
    """
    解析输入文件中的字段，优先处理正常字段，
    对特殊字段（第四个部分为1）从其下方authToken提取内容替换后处理，
    最后写入指定目录的文件中

    参数:
        source_file_path: 源文件的完整路径
        target_dir: 目标目录路径
        output_filename: 输出文件的名称
    """
    # 组合目标文件的完整路径
    target_file_path = os.path.join(target_dir, output_filename)

    # 定义匹配模式 - 匹配所有符合格式的字段
    field_pattern = r'(\w+)----(\w+)----[^-]+----(\w+)----'
    # 定义authToken的匹配模式（提取:之前的部分）
    auth_token_pattern = r'"authToken":"([^:]+):'

    try:
        # 检查源文件是否存在
        if not os.path.exists(source_file_path):
            print(f"错误：源文件不存在 - {source_file_path}")
            return

        # 检查目标目录是否存在，如果不存在则创建
        if not os.path.exists(target_dir):
            os.makedirs(target_dir, exist_ok=True)
            print(f"已创建目标目录：{target_dir}")

        # 读取输入文件内容
        with open(source_file_path, 'r', encoding='utf-8') as f:
            content = f.read()

        # 查找所有匹配的字段及其位置
        results = []
        pos = 0

        # 循环查找所有字段
        while pos < len(content):
            # 在当前位置查找下一个字段
            match = re.search(field_pattern, content[pos:])
            if not match:
                break

            # 获取匹配到的字段组
            part1, part2, part4 = match.groups()
            # 计算当前匹配在原始内容中的位置
            match_start = pos + match.start()
            match_end = pos + match.end()

            # 处理当前字段
            if part4 != '1':
                # 正常字段：直接使用第四个部分
                transformed = f"{part1}{part2}\t{part4}"
                results.append(transformed)
                print(f"处理正常字段：{transformed}")
            else:
                # 特殊字段：从字段下方查找authToken替换1的位置
                # 在当前字段后面查找authToken
                token_match = re.search(auth_token_pattern, content[match_end:])
                if token_match:
                    # 提取authToken中:之前的部分作为新的第四个部分
                    new_part4 = token_match.group(1)
                    transformed = f"{part1}{part2}\t{new_part4}"
                    results.append(transformed)
                    print(f"修复特殊字段：{transformed}")
                else:
                    print(f"警告：特殊字段 {part1}----{part2}----...----1---- 下方未找到authToken，已跳过")

            # 移动到下一个位置继续查找
            pos = match_end

        if not results:
            print("未找到任何可处理的字段")
            return

        # 将结果写入输出文件
        with open(target_file_path, 'w', encoding='utf-8') as f:
            for result in results:
                f.write(result + '\n')

        print(f"处理完成！共解析出 {len(results)} 个字段，结果已保存到 {target_file_path}")

    except PermissionError:
        print(f"错误：没有权限访问文件或目录，请检查权限设置")
    except Exception as e:
        print(f"处理过程中发生错误：{str(e)}")


if __name__ == "__main__":
    # 示例：根据需要修改这些路径
    source_path = r"C:\Users\a8199\Downloads\account_info.txt" # 源文件的完整路径
    target_directory = r"C:\Users\a8199\Desktop"  # 目标目录路径
    output_name = "parsed_results2.txt"  # 输出文件的名称

    # 调用函数进行处理
    parse_and_process_fields(source_path, target_directory, output_name)
