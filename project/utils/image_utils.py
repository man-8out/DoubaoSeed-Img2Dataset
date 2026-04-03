import os
import base64
import mimetypes
from project.config.settings import SUPPORTED_EXTENSIONS

def image_to_base64_data_uri(image_path):
    """
    将本地图片转换为 Data URI 格式的 Base64 字符串。
    格式：data:image/jpeg;base64,/9j/4AAQSkZJRg...
    """
    if not os.path.exists(image_path):
        print(f"错误：文件 '{image_path}' 不存在。")
        return None

    try:
        # 获取文件的 MIME 类型
        mime_type, _ = mimetypes.guess_type(image_path)
        if not mime_type:
            ext = os.path.splitext(image_path)[1].lower()
            if ext == '.png':
                mime_type = 'image/png'
            elif ext in ['.jpg', '.jpeg']:
                mime_type = 'image/jpeg'
            elif ext == '.webp':
                mime_type = 'image/webp'
            else:
                mime_type = 'image/jpeg'  # 默认兜底

        # 读取并编码
        with open(image_path, "rb") as image_file:
            encoded_string = base64.b64encode(image_file.read()).decode('utf-8')

        # 组装成 Data URI
        data_uri = f"data:{mime_type};base64,{encoded_string}"
        return data_uri

    except Exception as e:
        print(f"转换过程中发生错误：{e}")
        return None


def get_image_files(directory):
    """
    遍历目录中的所有图片文件
    """
    image_files = []
    
    for root, _, files in os.walk(directory):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in SUPPORTED_EXTENSIONS:
                image_files.append(os.path.join(root, file))
    
    return image_files
