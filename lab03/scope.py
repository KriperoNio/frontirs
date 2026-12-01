import os
        
class Scope():
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, value=None):
        if not hasattr(self, "_initialized"):
            self.api_key = os.environ["LLM_API_KEY"]
            self.base_url = os.environ["LLM_BASE_URL"]
            self.model_name = os.environ["LLM_MODEL"]
            self._initialized = True