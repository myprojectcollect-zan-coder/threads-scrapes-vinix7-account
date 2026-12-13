import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
json_path = BASE_DIR / "results" / "profile_post_1.json"

with json_path.open("r", encoding="utf-8") as file:
          datas = json.load(file)
          for data in datas.items():
                    for thread in data[1]:
                              user_comments = [{}]
                              user_comments[0].update( {"username": thread["username"],"comment":thread["text"] } )
                              print(user_comments, "\n")