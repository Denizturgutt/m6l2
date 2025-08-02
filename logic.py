import json
import time
import PIL.Image
from config import *
import requests

import base64
import PIL 
import io



class Asd:
    def __init__(self, url, api_key, secret_key):
        self.URL = url
        self.AUTH_HEADERS = {
            'X-Key': f'Key {api_key}',
            'X-Secret': f'Secret {secret_key}',
        }


    def get_pipeline(self):
        response = requests.get(self.URL + 'key/api/v1/pipelines', headers=self.AUTH_HEADERS)
        data = response.json()
        return data[0]['id']


    def generate(self, prompt, pipeline, images=1, width=1024, height=1024):
        params = {
                    "type": "GENERATE",
        "style": "string",
        "width": 1024,
        "height": 1024,
        "num_images": 1,
        "negativePromptDecoder": "bright colors, acidity, high contrast",
        "generateParams": {
        "query": f"Fluffy cat with glasses",
            }
        }

        data = {
            'pipeline_id': (None, pipeline),
            'params': (None, json.dumps(params), 'application/json')
        }
        response = requests.post(self.URL + 'key/api/v1/pipeline/run', headers=self.AUTH_HEADERS, files=data)
        data = response.json()
        return data['uuid']
    
    def check_generation(self, request_id, attempts=10, delay=10):
        while attempts > 0:
            response = requests.get(self.URL + 'key/api/v1/pipeline/status/' + request_id, headers=self.AUTH_HEADERS)
            data = response.json()
            if data['status'] == 'DONE':
                return data['result']['files']

            attempts -= 1
            time.sleep(delay)
def func1(prompt, negative_prompt=""):
        api = FusionBrainAPI('https://api-key.fusionbrain.ai/', "60B6DCFACB5B0372DE9632FB7FB40086", "5CEFC11CA76F781FC09125D4707C8C4F") # type: ignore
        pipeline_id = api.get_pipeline()
        uuid = api.generate(prompt, pipeline_id, negative_prompt)
        files = api.check_generation(uuid)
        return files[0]

def func2(base_64_str, output_path):
        image_str = base64.b64decode(base_64_str)
        image = PIL.Image.open(io.BytesIO(image_str))
        image = image.convert("RGB")
        image.save(output_path, "pgn")

if __name__ == '__main__':
     func2(func1("pikachu","angry"),"cikti.png")