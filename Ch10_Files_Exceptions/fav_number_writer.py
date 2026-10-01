from pathlib import Path
import json

path = Path('fav_number.json')
fav_num = int(input("Enter your favorite number: "))
contents = json.dumps(fav_num)
path.write_text(contents)