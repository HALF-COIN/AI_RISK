# 环境变量读取配置
# backend/config.py
from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    # 数据库配置
    POSTGRES_USER: str = "postgres"
    POSTGRES_PASSWORD: str = "postgres"
    POSTGRES_HOST: str = "postgres"
    POSTGRES_PORT: int = 5432
    POSTGRES_DB: str = "anti_fraud"

    # Celery异步任务配置
    CELERY_BROKER_URL: str = "redis://redis:6379/0"
    CELERY_RESULT_BACKEND: str = "redis://redis:6379/1"

    # 大模型API配置
    DASHSCOPE_API_KEY: str = ""

    # 数据库连接串，自动拼接
    @property
    def SQLALCHEMY_DATABASE_URL(self):
        return f"postgresql://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"

    # 加载.env文件
    class Config:
        env_file = ".env"

# 单例模式，全局只用一个settings实例
@lru_cache()
def get_settings():
    return Settings()

# 全局暴露settings，其他文件直接导入用
settings = get_settings()