# Celery异步任务入口配置
# backend/celery_app.py
from celery import Celery
from config import settings

# 初始化Celery实例
celery = Celery(
    "anti_fraud_tasks",
    broker=settings.CELERY_BROKER_URL,
    backend=settings.CELERY_RESULT_BACKEND,
    # 注册业务任务模块
    include=["tasks.parse_tasks"]
)

# 完整的生产级配置
celery.conf.update(
    # 1. 基础序列化配置：安全+跨语言兼容
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",

    # 2. 时区配置：国内上海时区，避免时间错乱
    timezone="Asia/Shanghai",
    enable_utc=True,

    # 3. 任务超时&结果保留：避免任务卡死、结果过期
    task_time_limit=3600,
    result_expires=86400,

    # 4. 队列路由：任务隔离，大任务不堵小任务
    task_routes={
        "tasks.parse_tasks.parse_email_task": {"queue": "parse_queue"},
        "tasks.parse_tasks.parse_excel_task": {"queue": "parse_queue"},
        "tasks.parse_tasks.llm_risk_analysis_task": {"queue": "llm_queue"},
    },

    # 5. 监控事件：支持Flower监控，任务状态可追溯
    worker_send_task_events=True,
    task_send_sent_event=True,
)

if __name__ == "__main__":
    celery.start()