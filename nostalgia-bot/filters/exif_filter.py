import exifread
from io import BytesIO

def filter_by_exif(items):
    out = []
    for item in items:
        try:
            tags = exifread.process_file(BytesIO(item["content"]), stop_tag="DateTimeOriginal")
            date = tags.get("EXIF DateTimeOriginal")
            if date:
                year = str(date).split(":")[0]
                if "200" in year or "201" in year:
                    item["exif_date"] = year
            out.append(item)
        except:
            continue
    return out
