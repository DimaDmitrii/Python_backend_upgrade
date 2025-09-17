from starlette.config import Config

config = Config(".env")

OS_STORAGE_FILE = config('OS_STORAGE_FILE')

GIST_ID = config('GIST_ID')
GITHUB_TOKEN = config('GITHUB_TOKEN')
CLOUD_STORAGE_FILE = config('CLOUD_STORAGE_FILE')

