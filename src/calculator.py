import json
import os

def load_env_config(env_name=None):
    target_env = env_name or os.getenv("APP_ENV", "development")
    config_path = os.path.join(os.path.dirname(__file__), "..", "config", "environments.json")
    with open(config_path, "r", encoding="utf-8") as f:
        all_configs = json.load(f)
    return all_configs.get(target_env, all_configs["development"])

def calculate_average(scores):
    # Luu y: Chua xu ly danh sach rong (se de Kien phat hien o Buoc 8)
    return round(sum(scores) / len(scores), 2)
