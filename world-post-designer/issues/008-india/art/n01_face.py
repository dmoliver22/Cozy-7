"""Page 1: the face of Ananda Ranga Pillai, cut from the portrait of page 4. Usage: python3 -I art/n01_face.py images"""
import sys
from PIL import Image
i = Image.open(sys.argv[1] + '/n04-pillai.jpg'); i.crop((610, 20, 1110, 734)).save(sys.argv[1] + '/n01-face.jpg', quality=93)
