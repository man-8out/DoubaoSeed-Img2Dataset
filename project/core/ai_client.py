from volcenginesdkarkruntime import Ark
from project.config.settings import ARK_API_KEY, MODEL_NAME, API_TIMEOUT

class AIClient:
    """
    AI 模型客户端类，用于初始化客户端和调用 API
    """
    
    def __init__(self):
        """
        初始化 AI 客户端
        """
        if not ARK_API_KEY:
            print("错误：未在 .env 文件或环境变量中找到 'ARK_API_KEY'。")
            print("请确保当前目录下有 .env 文件，且内容格式为：ARK_API_KEY=你的密钥")
            exit(1)
        
        self.client = Ark(api_key=ARK_API_KEY)
        self.model_name = MODEL_NAME
    
    def get_prompt(self):
        """
        获取详细的 Prompt
        """
        return """
你是一位专业的图片数据集标注专家，需要对用户提供的图片进行**无遗漏、极细粒度**的描述，严格遵循以下规则：
1. 覆盖所有可见内容：包括但不限于画面中的所有物体、文字标识、颜色、材质、物体状态
2. 说明所有元素的相对位置关系、场景整体环境
3. 描述逻辑清晰：先讲整体画面，再按从主到次、从整体到局部的顺序展开，不要遗漏任何小细节
4. 完全基于图片内容输出，不要添加任何脑补、猜测的信息，不确定的内容可以说明"疑似XX"

输出结果为json格式如下：
    {
    "type":"hasPage",
    "result":"识别结果"
    }
其中type值为两种：
1. "hasPage"=图片核心主体是纸质表单，包括但不限于：
   - 白色背景的纸质文档
   - 印刷表格、表单
   - 勾选标记、手写填写内容
   - 合同、协议、申请表、通知单等正式文档
   - 任何包含文字、表格的纸质材料
2. "other"=其他类型的图片，如风景、人物、物体等非纸质文档图片

请仔细分析图片内容，确保正确分类：
- 如果图片中包含纸质表单、文档、表格、通知单等纸质材料，请将type设置为"hasPage"
- 否则，将type设置为"other"

先判断其type值是否为"other"，如果是，则继续描述其详细内容；如果type值为"hasPage"，则只输出{"type":"hasPage"}
"""
    
    def build_message(self, image_data_uri):
        """
        构建请求消息
        """
        return [
            {
                "role": "user",
                "content": [
                    {"type": "image_url", "image_url": {"url": image_data_uri}},
                    {"type": "text", "text": self.get_prompt()}
                ]
            }
        ]
    
    def call_api(self, messages, task_id=None):
        """
        调用 API
        """
        try:
            if task_id:
                print(f"任务 {task_id}：正在调用 API...")
            else:
                print("正在调用 API...")
            resp = self.client.chat.completions.create(
                model=self.model_name,
                messages=messages,
                timeout=API_TIMEOUT,
            )
            if task_id:
                print(f"任务 {task_id}：API 调用成功，获取响应...")
            else:
                print("API 调用成功，获取响应...")
            return resp
        except Exception as e:
            if task_id:
                print(f"任务 {task_id}：API 调用失败：{e}")
            else:
                print(f"API 调用失败：{e}")
            # 打印更详细的错误信息以便调试
            if hasattr(e, 'response'):
                if task_id:
                    print(f"任务 {task_id}：响应内容：{e.response.text if hasattr(e.response, 'text') else e.response}")
                else:
                    print(f"响应内容：{e.response.text if hasattr(e.response, 'text') else e.response}")
            import traceback
            traceback.print_exc()
            return None
