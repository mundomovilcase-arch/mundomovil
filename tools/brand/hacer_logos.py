"""Quita el fondo blanco de los logos de Mundo Móvil y genera wordmark, wordmark-light e íconos."""
import pathlib
from PIL import Image, ImageDraw, ImageFilter, ImageChops
B = pathlib.Path(__file__).parent

def sin_fondo(src):
    im = Image.open(B / src)
    if im.mode == 'RGBA' and im.getextrema()[3][0] < 255:   # ya viene con fondo transparente
        return im.crop(im.getbbox())
    im = im.convert('RGB')
    w = ImageChops.darker(ImageChops.darker(*im.split()[:2]), im.split()[2])   # min(r,g,b)
    m = w.point(lambda v: 255 if v > 228 else 0)
    W, H = m.size
    for x in range(0, W, 8):
        for y in (0, H - 1):
            if m.getpixel((x, y)) == 255: ImageDraw.floodfill(m, (x, y), 128)
    for y in range(0, H, 8):
        for x in (0, W - 1):
            if m.getpixel((x, y)) == 255: ImageDraw.floodfill(m, (x, y), 128)
    bg = m.point(lambda v: 255 if v == 128 else 0)
    edge = ImageChops.subtract(bg.filter(ImageFilter.MaxFilter(3)), bg)
    soft = w.point(lambda v: max(0, min(255, (255 - v) * 255 // 70)))     # borde suavizado según qué tan blanco es
    a = Image.new('L', im.size, 255)
    a.paste(0, mask=bg); a.paste(soft, mask=edge)
    out = im.convert('RGBA'); out.putalpha(a)
    return out.crop(out.getbbox())

def ajustar(im, w):
    return im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)

plano, plata = sin_fondo('logo-plano.webp'), sin_fondo('logo-plateado.webp')
ajustar(plano, 900).save(B / 'wordmark.png', optimize=True)          # sobre fondos claros
ajustar(plata, 900).save(B / 'wordmark-light.png', optimize=True)    # sobre fondos oscuros
# ícono: la esfera roja del logo plano, recortada en círculo, sobre cuadro blanco redondeado
W, H = plano.size
z = plano.crop((int(W * .44), int(H * .28), int(W * .66), int(H * .62)))
red = z.convert('RGB').point(lambda v: v)
px = red.load(); xs, ys = [], []
for y in range(z.height):
    for x in range(z.width):
        r, g, b = px[x, y]
        if r > 170 and g < 90 and b < 90: xs.append(x); ys.append(y)
x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
d0 = max(x1 - x0, y1 - y0); d = int(d0 * .93); cx, cy = (x0 + x1) // 2 + int(d0 * .045), (y0 + y1) // 2   # el rojo se carga a la izquierda: se corre el centro y se deja fuera el trazo de la M
z = z.crop((cx - d // 2, cy - d // 2, cx - d // 2 + d, cy - d // 2 + d))
circ = Image.new('L', z.size, 0); ImageDraw.Draw(circ).ellipse((0, 0, d - 1, d - 1), fill=255)
z.putalpha(ImageChops.multiply(z.getchannel('A'), circ))
for n in (512, 256, 128):
    ic = Image.new('RGBA', (n, n), (0, 0, 0, 0))
    ImageDraw.Draw(ic).rounded_rectangle((0, 0, n - 1, n - 1), radius=n // 5, fill=(255, 255, 255, 255))
    t = z.resize((round(n * .8), round(n * .8)), Image.LANCZOS)
    ic.alpha_composite(t, ((n - t.width) // 2, (n - t.height) // 2))
    ic.save(B / f'mark{n}.png', optimize=True)
print('ok', plano.size, plata.size)
