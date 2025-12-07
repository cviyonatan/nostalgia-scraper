import time
import random
from agents.flickr_agent import run_flickr
from agents.vk_agent import run_vk
from agents.youtube_agent import run_youtube
from filters.resolution_filter import filter_by_resolution
from filters.exif_filter import filter_by_exif
from filters.oldness_score import compute_oldness
from config import STORAGE_DIR
import os

def save_file(path, content):
    full_path = os.path.join(STORAGE_DIR, path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "wb") as f:
        f.write(content)

def pipeline():
    print("🔍 Старт нового цикла поиска...")
    
    all_items = []

    for agent in [run_flickr, run_vk, run_youtube]:
        try:
            items = agent()
            all_items.extend(items)
        except Exception as e:
            print("Ошибка агента:", e)

    print(f"Получено сырых элементов: {len(all_items)}")

    filtered = filter_by_resolution(all_items)
    filtered = filter_by_exif(filtered)

    print(f"После фильтрации осталось: {len(filtered)}")

    for item in filtered:
        item["nostalgia_score"] = compute_oldness(item)

    filtered.sort(key=lambda x: x["nostalgia_score"], reverse=True)

    for item in filtered[:50]:
        save_file(item["save_path"], item["content"])

    print("Цикл завершён.\n")

if __name__ == "__main__":
    while True:
        pipeline()
        sleep_time = random.randint(1200, 2400)
        print(f"Ждем {sleep_time} секунд...\n")
        time.sleep(sleep_time)
