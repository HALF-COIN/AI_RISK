# 异步任务Worker配置
# backend/tasks/worker.py
# 导入Celery实例，暴露给Docker的启动命令
from ..celery_app import celery

worker = celery

if __name__ == "__main__":
    worker.worker_main()