# Celery异步任务入口配置
# backend/celery_app.py
import os
from celery import Celery
from celery.schedules import crontab

# 从环境变量读取 Redis 连接
# 对应 .env 文件中的配置
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")

# 初始化 Celery 应用
celery_app = Celery(
    "anti_fraud_tasks",  # 应用名
    broker=REDIS_URL,  # 消息队列
    backend=REDIS_URL,  # 结果存储
    include=["tasks.parse_tasks"]  # 自动发现任务模块
)

# 高级配置
celery_app.conf.update(
    # 序列化配置：使用 JSON 保证跨语言兼容性
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",

    # 时区配置
    timezone="Asia/Shanghai",
    enable_utc=True,

    # 任务超时设置（防止僵尸任务）
    task_time_limit=3600,  # 硬超时：1小时后强制杀死
    task_soft_time_limit=3000,  # 软超时：50分钟时抛出异常让任务清理

    # 结果过期时间：24小时后自动清理，避免 Redis 内存溢出
    result_expires=86400,

    # 开启任务事件，供 Flower 监控
    worker_send_task_events=True,
    task_send_sent_event=True,

    # 队列路由：将不同任务分发到不同队列
    task_routes={
        "tasks.parse_tasks.parse_email": {"queue": "parse_queue"},
        "tasks.parse_tasks.parse_excel": {"queue": "parse_queue"},
        "tasks.parse_tasks.llm_analysis": {"queue": "llm_queue"},
    }
)

# 可选：定时任务配置（如果需要）
# celery_app.conf.beat_schedule = {
#     'daily-risk-report': {
#         'task': 'tasks.stats_tasks.daily_report',
#         'schedule': crontab(hour=0, minute=0),
#     },
# }