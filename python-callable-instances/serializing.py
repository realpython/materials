import json

import yaml


class JsonSerializer:
    def __call__(self, data):
        return json.dumps(data, indent=4)


class YamlSerializer:
    def __call__(self, data):
        return yaml.dump(data)


class DataSerializer:
    def __init__(self, serializing_strategy):
        self.serializing_strategy = serializing_strategy

    def serialize(self, data):
        return self.serializing_strategy(data)
