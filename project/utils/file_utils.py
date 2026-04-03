import os
import json
from project.config.settings import PROCESSED_FILE

def ensure_directory(directory):
    """
    确保目录存在，如果不存在则创建
    """
    if not os.path.exists(directory):
        os.makedirs(directory)
        print(f"创建文件夹：{directory}")


def move_file(source_path, target_path):
    """
    移动文件
    """
    try:
        print(f"尝试移动文件到：{target_path}")
        os.rename(source_path, target_path)
        print(f"文件已移动到：{target_path}")
        return True
    except Exception as e:
        print(f"移动文件失败：{e}")
        return False


def load_processed_images():
    """
    加载已经处理过的图片路径
    """
    if os.path.exists(PROCESSED_FILE):
        with open(PROCESSED_FILE, "r", encoding="utf-8") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []
    return []


def save_processed_images(processed_images):
    """
    保存已经处理过的图片路径
    """
    with open(PROCESSED_FILE, "w", encoding="utf-8") as f:
        json.dump(processed_images, f, ensure_ascii=False, indent=2)
