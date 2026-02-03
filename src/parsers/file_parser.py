import json
from src.parsers.base_parser import BaseParser

class FileParser(BaseParser):
    def parse_json(self, file_path: str):
        with open(file_path, 'r') as f:
            data = json.load(f)
            return self.parse(data.get('content', ''), metadata=data.get('metadata'))

    def parse_text(self, file_path: str):
        with open(file_path, 'r') as f:
            content = f.read()
            return self.parse(content)
