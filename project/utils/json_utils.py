import json
import re

def parse_json(json_string):
    """
    解析 JSON 字符串，处理无效控制字符
    """
    try:
        # 清理 JSON 字符串中的无效控制字符
        # 移除所有控制字符（除了换行符和制表符）
        json_string = re.sub(r'[\x00-\x1f\x7f]', '', json_string)
        # 尝试解析清理后的 JSON
        result_json = json.loads(json_string)
        return result_json
    except json.JSONDecodeError as e:
        print(f"解析 JSON 结果失败：{e}")
        return None
