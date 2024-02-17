import json
import os
from typing import Union
from pathlib import Path
import logging


logger = logging.getLogger(__name__)

DEFAULT_CONFIG_PATH = Path.home() / ".my-llm-copilot/config.json"

print(DEFAULT_CONFIG_PATH)

class Config:
    
    def __init__(self,
                 name: str = None,
                 config_path: Union[Path, str] = DEFAULT_CONFIG_PATH,
                 data_dir: Union[Path, str] = None):
        
        self.name = name
        self.config_path = Path(config_path)
        self.data_dir = Path(data_dir)
        
        return

    @classmethod
    def load(cls, config_path: Path = DEFAULT_CONFIG_PATH):
        
        try:
            with open(config_path, "r") as f:
                
                return cls(**json.load(f))
            
        except FileNotFoundError as e:
            
            logger.error("File is not found. Run setup procedure.")
            
            raise e
        
    @classmethod
    def create(cls, name: str, data_dir: Path, config_path: Path = DEFAULT_CONFIG_PATH):
        
        conf = cls(name, config_path, data_dir)
        
        conf_parent_dir = conf.config_path.parents[0]
        
        if not conf_parent_dir.is_dir():
            
            os.makedirs(conf_parent_dir, exist_ok=True)
            
        if not data_dir.is_dir():
            
            os.makedirs(data_dir, exist_ok=True)
        
        conf.to_json()
        logger.info(f"Config written to {conf.config_path}.")
        
        return conf
    
    def to_json(self):
        
        with open(self.config_path, "w") as f:
            
            json.dump(
                {"name": self.name, 
                 "config_path": str(self.config_path), 
                 "data_dir": str(self.data_dir)},
                f
            )
            
        return
    