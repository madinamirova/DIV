import requests
from pathlib import Path 

CURRENT_DIR = Path(__file__).parent
IMAGES_DIR = CURRENT_DIR / 'images'
IMAGES_DIR.mkdir(exist_ok=True, parents=True)   # ✅


def path_yarat(adamin_adi, sheklin_formati):
    file_path = IMAGES_DIR / f'{adamin_adi}.{sheklin_formati}'
    return file_path

print(path_yarat('ali', 'png'))


print('faylin yeri' , CURRENT_DIR)
print("salam")

