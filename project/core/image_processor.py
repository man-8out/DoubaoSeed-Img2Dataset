import os
import time
from project.utils.image_utils import image_to_base64_data_uri
from project.utils.json_utils import parse_json
from project.utils.file_utils import ensure_directory, move_file
from project.config.settings import HAS_PAGE_FOLDER, OTHER_FOLDER, DESCRIPTION_FOLDER

class ImageProcessor:
    """
    图片处理类，用于处理单个图片的完整流程
    """
    
    def __init__(self, ai_client):
        """
        初始化图片处理器
        """
        self.ai_client = ai_client
    
    def process_image(self, image_path, task_id):
        """
        处理单个图片文件
        返回 True 表示处理成功，False 表示处理失败
        """
        success = False
        start_time = time.time()
        print(f"\n=== 任务 {task_id} 正在处理图片：{image_path} ===")
        
        # 1. 转换图片为 base64
        image_data_uri = image_to_base64_data_uri(image_path)
        
        if image_data_uri:
            print(f"任务 {task_id}：图片转换成功 (长度：{len(image_data_uri)} 字符)。")
            print(f"任务 {task_id}：正在调用模型进行详细分析...\n")
            
            # 2. 构建请求消息
            messages = self.ai_client.build_message(image_data_uri)
            
            # 3. 调用 API
            from project.utils.log_utils import log_task_waiting_api, log_task_api_return
            log_task_waiting_api(task_id)
            response = self.ai_client.call_api(messages, task_id)
            log_task_api_return(task_id)
            
            if response:
                # 4. 输出结果
                print(f"任务 {task_id}：--- 模型详细分析结果 ---")
                print(response.choices[0].message.content)
                print(f"任务 {task_id}：\n--- 结束 ---")
                print(f"任务 {task_id}：{response.created}")
                
                # 5. 解析模型返回的结果
                result_json = parse_json(response.choices[0].message.content)
                
                if result_json:
                    image_type = result_json.get("type", "other")
                    print(f"任务 {task_id}：图片类型：{image_type}")
                    
                    # 6. 确定目标文件夹
                    if image_type == "hasPage":
                        target_folder = HAS_PAGE_FOLDER
                    else:
                        target_folder = OTHER_FOLDER
                    
                    # 7. 创建目标文件夹（如果不存在）
                    ensure_directory(target_folder)
                    
                    # 8. 移动图片到目标文件夹
                    # 保持原始文件名
                    image_name = os.path.basename(image_path)
                    target_path = os.path.join(target_folder, image_name)
                    if move_file(image_path, target_path):
                        success = True
                        
                        # 9. 对于 type 为 "other" 的图片，将 result 保存为 .txt 文件
                        if image_type == "other" and "result" in result_json:
                            # 提取 result 内容
                            result_content = result_json.get("result", "")
                            # 创建 "详情描述" 文件夹（如果不存在）
                            ensure_directory(DESCRIPTION_FOLDER)
                            # 创建 .txt 文件路径，使用与图片相同的名称
                            txt_file_name = os.path.splitext(image_name)[0] + ".txt"
                            txt_file_path = os.path.join(DESCRIPTION_FOLDER, txt_file_name)
                            # 写入 .txt 文件
                            with open(txt_file_path, "w", encoding="utf-8") as txt_file:
                                txt_file.write(result_content)
                            print(f"任务 {task_id}：结果已保存到：{txt_file_path}")
                        
                    else:
                        success = False
                else:
                    print(f"任务 {task_id}：解析结果失败，跳过图片移动操作")
                    success = False
        else:
            print(f"任务 {task_id}：未能生成图片数据，跳过此文件。")
            success = False
        
        # 计算并输出响应时间
        end_time = time.time()
        response_time = end_time - start_time
        print(f"任务 {task_id}：图片处理完成，响应时间：{response_time:.2f} 秒")
        
        return success

import uuid
from project.utils.log_utils import log_task_start, log_task_waiting_api, log_task_api_return, log_task_end

def process_image_wrapper(processor, image_path, processed_images):
    """
    处理单个图片的包装函数，用于并发执行
    """
    # 生成唯一任务 ID
    task_id = str(uuid.uuid4())[:8]
    print(f"\n任务 {task_id} 开始处理图片：{image_path}")
    
    # 记录任务开始
    log_task_start(task_id, image_path)
    
    # 执行图片处理
    success = processor.process_image(image_path, task_id)
    
    # 记录任务结束
    log_task_end(task_id, success)
    
    if success:
        # 记录已处理的图片
        processed_images.append(image_path)
        # 每处理完一个图片就保存一次，确保即使程序中断也能恢复
        from project.utils.file_utils import save_processed_images
        save_processed_images(processed_images)
    
    print(f"任务 {task_id} 处理完成，成功：{success}")
    return success
