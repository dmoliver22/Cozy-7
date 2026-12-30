"""One to six, by brush. python3 -P (see brush.py). Writes one overlay, 312 x 447."""
from brush import put
RED = '#b5121b'
pos = [('一', 146, -4, 34), ('二', 146, 117, 34), ('三', -3, 227, 32), ('四', 156, 227, 32), ('五', -3, 338, 32), ('六', 156, 338, 32)]
g = ''.join(put(c, x, y, s, RED) for c, x, y, s in pos)
open(sys.argv[1], 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 312 447">{g}</svg>'); print('ok')
