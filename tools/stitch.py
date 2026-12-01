import sys
from PIL import Image
# uso: stitch.py saida.jpg tile00 tile386_0 tile0_281 tile386_281
out_path, *tiles = sys.argv[1:]
offs = [(0, 0), (386, 0), (0, 281), (386, 281)]
out = Image.new('RGB', (1536, 1024))
for (x, y), t in zip(offs, tiles):
    im = Image.open(t).convert('RGB')
    if im.size != (1150, 743):
        im = im.resize((1150, 743), Image.LANCZOS)
    out.paste(im, (x, y))
out.save(out_path, quality=95)
print(out_path, out.size)
