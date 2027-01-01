"""Pages 4 and 5: the portrait of Ananda Ranga Pillai (1904 collotype, printed in ink); NASA's full moon, its black sky lifted to the black of the page."""
import sys
from PIL import Image, ImageOps
import numpy as np
pil, moon, out = sys.argv[1:4]
i = Image.open(pil).convert('L').crop((236, 498, 1864, 2544)); i = ImageOps.autocontrast(i, cutoff=(.4, .3)); print(i.size); i.save(out + '/n04-pillai.jpg', quality=93)
m = np.asarray(Image.open(moon).convert('L').crop((70, 71, 2330, 2331))).astype(float); m = np.clip((m - 6) * 1.06, 0, 255) / 255
ink = np.array([0x14, 0x12, 0x11]); top = np.array([0xfd, 0xfa, 0xf2]); a = ink + (top - ink) * m[..., None]
Image.fromarray(a.round().astype('uint8')).save(out + '/n05-moon.jpg', quality=94)
