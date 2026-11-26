"""Downloads the KYRO site photos into ./images  (run:  python download_images.py)"""
import os, urllib.request
IMG = {
 "hero": "1710582307384-27d0eda069bb",
 "tower": "1623051786509-57224cdc43e1",
 "dusk": "1562979314-bee7453e911c",
 "arch": "1561321698-40ae82a47b9e",
 "film": "1757924330358-a48d65664dac",
 "sea": "1569758267239-d08deb78bb1a",
 "zoom": "1552133457-ce1d2d33cdfb",
 "night": "1653299311171-31939b3b84b0",
 "lv1": "1632743441209-8a09b8a37e25",
 "lv2": "1741764014072-68953e93cd48",
 "lv3": "1757924461488-ef9ad0670978",
 "lv4": "1738168279272-c08d6dd22002",
 "lv5": "1680416124510-5eae1beca412",
 "lv6": "1758448511322-8bfc73daf606",
 "bed": "1638454668466-e8dbd5462f20",
 "kit": "1512914890251-2f96a9b0bbe2",
 "pool": "1580041065738-e72023775cdc",
 "gard": "1512915922686-57c11dde9b6b",
 "m1": "1562077790-b946f1c6106e",
 "m2": "1658455803229-814a2d1e8e0f",
 "m3": "1557846866-1044ce05700b",
 "m4": "1709257260039-5cc911bbd625",
 "m5": "1702382930514-9759f4ca5469"
}
os.makedirs("images", exist_ok=True)
for key, pid in IMG.items():
    out = os.path.join("images", key + ".jpg")
    if os.path.exists(out) and os.path.getsize(out) > 5000:
        print("have", key); continue
    url = "https://images.unsplash.com/photo-%s?auto=format&fit=crop&q=75&w=1920" % pid
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=30) as r, open(out, "wb") as f:
            f.write(r.read())
        print("ok  ", key)
    except Exception as e:
        print("FAIL", key, e)
print("Done. Photos are in the images folder.")
