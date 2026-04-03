import concurrent.futures
import time
import sys
import os

# 添加项目根目录到 Python 路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from project.config.settings import TARGET_DIRECTORY, MAX_WORKERS
from project.utils.image_utils import get_image_files
from project.utils.file_utils import load_processed_images
from project.core.ai_client import AIClient
from project.core.image_processor import ImageProcessor, process_image_wrapper

def main():
    """
    主函数，用于启动流程、参数校验、并发控制
    """
    try:
        # 记录总开始时间
        total_start_time = time.time()
        
        # 1. 初始化 AI 客户端
        print("正在初始化 AI 客户端...")
        ai_client = AIClient()
        print("AI 客户端初始化成功")
        
        # 2. 初始化图片处理器
        print("正在初始化图片处理器...")
        processor = ImageProcessor(ai_client)
        print("图片处理器初始化成功")
        
        # 3. 获取文件夹中的所有图片文件
        print(f"正在扫描目录 '{TARGET_DIRECTORY}' 中的图片文件...")
        image_files = get_image_files(TARGET_DIRECTORY)
        
        if not image_files:
            print(f"错误：在目录 '{TARGET_DIRECTORY}' 中未找到图片文件。")
            return
        
        # 4. 加载已经处理过的图片
        processed_images = load_processed_images()
        print(f"已处理 {len(processed_images)} 个图片")
        
        # 5. 处理所有图片（包括已处理过的）
        unprocessed_images = image_files
        print(f"找到 {len(unprocessed_images)} 个图片文件，开始批处理...")
        
        # 6. 使用线程池并发处理图片
        with concurrent.futures.ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
            # 提交任务
            futures = []
            for image_path in unprocessed_images:
                future = executor.submit(process_image_wrapper, processor, image_path, processed_images)
                futures.append(future)
            
            # 等待所有任务完成
            print(f"\n正在并发处理 {len(futures)} 个图片，最大并发数：{MAX_WORKERS}")
            for i, future in enumerate(concurrent.futures.as_completed(futures)):
                try:
                    result = future.result()
                    print(f"\n第 {i+1}/{len(futures)} 个图片处理完成，成功：{result}")
                except Exception as e:
                    print(f"\n第 {i+1}/{len(futures)} 个图片处理失败：{e}")
        
        # 计算总处理时间
        total_end_time = time.time()
        total_response_time = total_end_time - total_start_time
        print(f"\n所有图片处理完成！")
        print(f"总处理时间：{total_response_time:.2f} 秒")
    except Exception as e:
        print(f"程序执行失败：{e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
