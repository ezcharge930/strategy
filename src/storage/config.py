import yaml
import os

class MartketConfig:
    def load_config():
        config_path = r'config\config.yaml'
        try:
            with open(config_path, 'r', encoding='utf-8') as file:
                config = yaml.safe_load(file)
            return config
        except FileNotFoundError:
            print(f'错误：配置文件{config_path}未找到')
            return None
        except yaml.YAMLError as e:
            print(f'解析配置文件时出错：{e}')
            return None

    config = load_config()

    if config:
        DB_PATH = config['database']['path']
        SYMBOL = config['symbol']
        API_FLAG = config['api']['flag']
        COLLECTION_INTERVAL = config['data_collection']['interval']
        MAX_COLLECTIONS = config['data_collection']['max_collection']
        CANDLE_URL = config['websocket']['candle_url']
        
        # print(f'数据库路径：{DB_PATH}')