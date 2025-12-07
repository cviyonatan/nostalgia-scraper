import requests
from config import FLICKR_KEY

def run_flickr():
    if not FLICKR_KEY:
        return []

    url = f"https://api.flickr.com/services/rest/?method=flickr.photos.search&api_key={FLICKR_KEY}&min_upload_date=2005-01-01&max_upload_date=2015-12-31&media=photos&format=json&nojsoncallback=1"

    r = requests.get(url).json()
    out = []

    for p in r.get("photos", {}).get("photo", []):
        photo_url = f"https://live.staticflickr.com/{p['server']}/{p['id']}_{p['secret']}.jpg"
        try:
            img = requests.get(photo_url, timeout=6).content
        except:
            continue

        out.append({
            "url": photo_url,
            "content": img,
            "width": 0,
            "height": 0,
            "exif_date": None,
            "save_path": f"photos/flickr/{p['id']}.jpg"
        })

    return out
