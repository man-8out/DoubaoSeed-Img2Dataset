import os
from dotenv import load_dotenv

# 加载 .env 文件中的环境变量
load_dotenv()

# API 配置
ARK_API_KEY = os.environ.get("ARK_API_KEY")
MODEL_NAME = "doubao-seed-2-0-pro-260215"
API_TIMEOUT = 300  # 超时时间（秒）

# 目录配置
TARGET_DIRECTORY = "./待处理图片"  #对于即将处理的图片的路径
HAS_PAGE_FOLDER = "纸质单图片"  #纸质单图片识别后的存放位置
OTHER_FOLDER = "正常图片"  #正常场景图片识别后的存放位置
DESCRIPTION_FOLDER = "txt文字描述"  #正常场景图片描述的存放位置 .txt文件
PROCESSED_FILE = "processed_images.json"  #已经处理过的图片存放位置 格式为json

# 并发配置
MAX_WORKERS = 10  # 最大并发数

# 图片支持的扩展名
SUPPORTED_EXTENSIONS = ['.jpg', '.jpeg', '.png', '.webp']
