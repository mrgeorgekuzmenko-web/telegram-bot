import config
API_ID = 2040
API_HASH = 'b18441a1ff607e10a989891a5462e627'
BOT_TOKEN = '7692750929:AAGBHeKdYJQ8aUwOLFCnfNPRdxoHANNMoaY'

HEADERS = {
    'X-Key': f'Key (config.API_KEY',
    'X-Secret': f'Secret (config.SECRET_KEY',
}
URL = 'https://api-key.fusionbrain.ai/'
API_KEY = '51659455A27026D9827252871516943E'
SEKRET_KEY = 'E7C8C8C66BEDA18624DE6557B9BC7E57'
params = {
    "type": "GENERATE",
    "numImages": 1,
    "width":1024,
    "height": 1024,
    "generateParams": {"query": ""}
}
files = {
    'pipeline_id': (None, 'a17740da-e8a0-4816-876a-74326c5c4cef'),
    'params': (None, (params),'application/json')
}
response = requests.post(URL + 'key/api/v1/pipeline/run',headers=HEADERS, files=files)
data = response.json()
attempts = 0
while attempts < 40:
    response = requests.get(URL + 'key/api/v1/pipeline/status/' + data['uuid'], headers=HEADERS)
data = response.json()
if data['status'] == 'DONE':
    asyncio.sleep(3)