import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
json_path = BASE_DIR / "results" / "profile_post_1.json"

OUTPUT_DIR = BASE_DIR / "data_sentiment"

OUTPUT_DIR.mkdir(exist_ok=True, parents=True)

with json_path.open("r", encoding="utf-8") as file:
          datas = json.load(file)
          user_comments = []
          for data in datas.items():
                    for thread in data[1]:
                              user_comments.append(
                                        {"nickname": thread["username"],"comment":thread["text"] }
                                        )
          with (OUTPUT_DIR / "user_comments_3.json").open("w", encoding="utf-8") as data_file3:
                    json.dump(user_comments, data_file3, indent=4, ensure_ascii=False)