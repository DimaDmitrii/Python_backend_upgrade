import requests
from model.AbstractJsonTaskModel import AbstractJsonTaskModel
from settings import GIST_ID, GITHUB_TOKEN, CLOUD_STORAGE_FILE

class TaskCloudModel(AbstractJsonTaskModel):

    def read_info(self):
        headers = {"Authorization": f"token {GITHUB_TOKEN}"}
        response = requests.get(
            f"https://api.github.com/gists/{GIST_ID}", 
            headers=headers
        )
        if response.status_code == 200:
            response_json = response.json()
            parsed_json = response_json['files'][CLOUD_STORAGE_FILE]['content']
            print("Задачи из облака успешно получены")
            return self._deserialize_tasks(parsed_json)
        else:
            print(f"Ошибка получения задач из Gist: {response.status_code} - {response.text}")
        return []
    
    def write_info(self, tasks):
        headers = {"Authorization": f"token {GITHUB_TOKEN}"}
        data = {
            "files" : {
                CLOUD_STORAGE_FILE : {
                    "content" : self._serialize_tasks(tasks)
                }
            }
        }
        response = requests.post(
            f"https://api.github.com/gists/{GIST_ID}", 
            headers=headers, 
            json=data
        )
        if response.status_code == 200:
            print(f"Задачи в облаке успешно обновлены")
        else:
            print(f"Ошибка обновления информации о задачах в Gist: {response.status_code} - {response.text}")
