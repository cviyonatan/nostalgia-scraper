def compute_oldness(item):
    score = 0
    if item["height"] <= 480: score += 1
    if item["width"] <= 480: score += 1
    if item.get("exif_date"):
        year = int(item["exif_date"])
        score += max(0, (2015 - year))
    return score
