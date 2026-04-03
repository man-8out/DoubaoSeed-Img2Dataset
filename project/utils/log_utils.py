import time
import threading

# 任务状态
task_status = {}
# 任务锁，用于线程安全
task_lock = threading.Lock()

def log_task_start(task_id, image_path):
    """
    记录任务开始
    """
    with task_lock:
        task_status[task_id] = {
            "status": "running",
            "image_path": image_path,
            "start_time": time.time(),
            "api_start_time": None,
            "api_end_time": None,
            "end_time": None
        }
        _print_task_status()

def log_task_waiting_api(task_id):
    """
    记录任务等待 API
    """
    with task_lock:
        if task_id in task_status:
            task_status[task_id]["status"] = "waiting_api"
            task_status[task_id]["api_start_time"] = time.time()
            _print_task_status()

def log_task_api_return(task_id):
    """
    记录任务 API 返回
    """
    with task_lock:
        if task_id in task_status:
            task_status[task_id]["status"] = "api_returned"
            task_status[task_id]["api_end_time"] = time.time()
            _print_task_status()

def log_task_end(task_id, success):
    """
    记录任务结束
    """
    with task_lock:
        if task_id in task_status:
            task_status[task_id]["status"] = "completed" if success else "failed"
            task_status[task_id]["end_time"] = time.time()
            _print_task_status()

def _print_task_status():
    """
    打印任务状态
    """
    print("\n=== 任务状态 ===")
    running_tasks = 0
    waiting_api_tasks = 0
    completed_tasks = 0
    failed_tasks = 0
    
    for task_id, status in task_status.items():
        if status["status"] == "running":
            running_tasks += 1
        elif status["status"] == "waiting_api":
            waiting_api_tasks += 1
        elif status["status"] == "completed":
            completed_tasks += 1
        elif status["status"] == "failed":
            failed_tasks += 1
    
    print(f"当前并发数：{running_tasks + waiting_api_tasks}")
    print(f"运行中任务：{running_tasks}")
    print(f"等待 API 任务：{waiting_api_tasks}")
    print(f"已完成任务：{completed_tasks}")
    print(f"失败任务：{failed_tasks}")
    
    # 打印详细任务状态
    print("\n详细任务状态：")
    for task_id, status in task_status.items():
        image_name = status["image_path"].split("\\")[-1]
        print(f"任务 {task_id} ({image_name}): {status['status']}")
    print("=== 任务状态结束 ===\n")
