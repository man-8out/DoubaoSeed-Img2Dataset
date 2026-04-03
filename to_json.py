import os
import json

def convert_to_json(txt_dir, img_dir, output_file):
    """
    将txt文件和对应图片转换为JSON数据集格式
    
    Args:
        txt_dir: txt文件目录路径
        img_dir: 图片文件目录路径
        output_file: 输出JSON文件路径
    """
    dataset = []
    
    # 遍历txt文件目录
    for txt_filename in os.listdir(txt_dir):
        if txt_filename.endswith('.txt'):
            # 获取文件名（不含扩展名）
            base_name = os.path.splitext(txt_filename)[0]
            txt_path = os.path.join(txt_dir, txt_filename)
            
            # 读取txt文件内容，处理编码问题
            try:
                with open(txt_path, 'r', encoding='utf-8') as f:
                    content = f.read().strip()
            except UnicodeDecodeError:
                try:
                    with open(txt_path, 'r', encoding='gbk') as f:
                        content = f.read().strip()
                except:
                    content = ""
            
            # 查找对应的图片文件
            img_extensions = ['.jpg', '.jpeg', '.png', '.gif']
            img_path = None
            
            for ext in img_extensions:
                potential_img = os.path.join(img_dir, base_name + ext)
                if os.path.exists(potential_img):
                    # 构建相对路径
                    img_path = f"images/{base_name}{ext}"
                    break
            
            # 如果找到对应的图片，添加到数据集
            if img_path:
                data = {
                    "messages": [
                        {"role": "user", "content": "<image>图中有什么"},
                        {"role": "assistant", "content": content}
                    ],
                    "images": [img_path]
                }
                dataset.append(data)
    
    # 保存为JSONL文件
    with open(output_file, 'w', encoding='utf-8') as f:
        for item in dataset:
            json.dump(item, f, ensure_ascii=False)
            f.write('\n')
    
    print(f"转换完成！共处理了{len(dataset)}个文件，结果保存在{output_file}")

if __name__ == "__main__":
    try:
        # 默认路径配置
        txt_dir = r"C:\文字描述图片内容\project\详情描述"
        img_dir = r"C:\文字描述图片内容\project\正常"
        output_file = r"C:\文字描述图片内容\数据集.jsonl"
        
        print(f"开始转换...")
        print(f"txt文件目录: {txt_dir}")
        print(f"图片目录: {img_dir}")
        print(f"输出文件: {output_file}")
        
        # 执行转换
        convert_to_json(txt_dir, img_dir, output_file)
    except Exception as e:
        print(f"错误: {e}")
        import traceback
        traceback.print_exc()