import re, os, urllib.request, sys
OUT = sys.argv[1]
L = {"balkuy": "villa-2-chambres-a-vendre-balkuy-ouagadougou",
     "zagtouli": "terrain-a-vendre-ouagadougou-zagtouly-ouagadougou",
     "nagrin": "maison-2-chambres-a-vendre-nagrin-ouagadougou"}
for k, slug in L.items():
    html = urllib.request.urlopen(f"https://www.roogobf.com/proprietes/{slug}").read().decode("utf-8", "ignore")
    urls = []
    for u in re.findall(r"https://txbxvpyftgpebgnuazaf\.supabase\.co/storage/v1/object/public/listing/[A-Za-z0-9_./-]+?\.(?:jpg|jpeg|png|webp)", html):
        if u not in urls: urls.append(u)
    d = os.path.join(OUT, k); os.makedirs(d, exist_ok=True)
    for i, u in enumerate(urls, 1):
        urllib.request.urlretrieve(u, os.path.join(d, f"p{i:02d}{os.path.splitext(u)[1]}"))
    print(k, len(urls))
