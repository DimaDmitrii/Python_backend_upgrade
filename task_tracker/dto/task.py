import requests

TASK_STATUSES = ['in procces', 'finished']

class Task:
    default_advice_phrase = "Нет советов по решению задачи"

    def __init__(
            self,
            task_id: int,
            task_name: str,
            task_status: str,
            decision: str = None
        ):
        self.__name = None
        self.__status = None
        self.id = task_id
        self.name = task_name
        self.status = task_status
        if decision is not None:
            self.decision = decision
    
    def __str__(self):
        return f"Задача №{self.id}:\n\t - {self.name} - статус {self.status}. Рекомендации по решению:\n\t - {self.decision}\n"
    
    def __repr__(self):
        return f"Задача №{self.id}:\n\t - {self.name} - статус {self.status}. Рекомендации по решению:\n\t - {self.decision}\n"

    @property
    def status(self):
        return self.__status

    @status.setter
    def status(self, new_status):
        if new_status not in TASK_STATUSES:
            raise Exception('Wrong status')
        self.__status = new_status
    
    @property
    def name(self):
        return self.__name
    
    @name.setter
    def name(self, new_name):
        self.__name = new_name
        advice = Task._ask_advice(self.__name)
        if advice is not None:
            self.decision = advice
        else:
            self.decision = self.default_advice_phrase
    
    @staticmethod
    def _ask_advice(task_text):
        token = "r1gIgfvuRpLf9646dl2cNIwqzfdOnlfAjHuVP_Fx"
        account_id = "6458c1a7166eb3175d44c2e621642361"
        uri = f"https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/run/@cf/meta/llama-3.1-8b-instruct"
        headers = {"Authorization": f"Bearer {token}"}
        data = {
            "prompt" : f"Посоветуй, как решить данную задачу: {task_text}"
        }
        response = requests.post(uri, headers=headers, json=data)
        if response.status_code == 200:
            parsed_json = response.json()
            return parsed_json['result']['response']
        else:
            print(f"Ошибка получения решения задачи из CloudFlare: {response.status_code} - {response.text}")
    
    def to_dict(self):
        return {
            'id' : self.id, 
            "name" : self.__name, 
            "status" : self.__status, 
            "decision" : self.decision
        }
    
    @staticmethod
    def from_dict(json_dict):
        new_task = Task(
            json_dict['id'],
            json_dict['name'],
            json_dict['status'],
            json_dict['decision']
        )
        # new_task.id = json_dict['id']
        # new_task.__name = json_dict['name']
        # new_task.__status = json_dict['status']
        # new_task.decision = json_dict['decision']
        return new_task
