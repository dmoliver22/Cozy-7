"""Page 6: a real letter of divorce, about 1805, three lines and a half. The words as printed in Hozumi 1942, p. 6 (NDL 1267423, frame 14, looked at); the setting is ours.
PYTHONPATH=../010-china/art python3 -P n06_letter.py <images>"""
import sys
from brush import column, put
K, R = '#141211', '#B5121B'; o = []; s = 7.2; X = 78
o.append(column('りゑん状', X, 9, 6, K, step=1.05))
for i, t in enumerate(('一其方事我等勝手に付', '此度離縁致し候然る上は', '向後何方え縁付候共差構', '無之仍如件')):
    o.append(column(t, X - 13 - i * 10.6, 3 if i == 0 else 9, s, R if i == 3 else K, step=1.04 if i == 0 else 1.0))
o.append(column('七月十一日', X - 13 - 4 * 10.6 + 1, 12, 5, K)); o.append(column('玉三郎', X - 13 - 5 * 10.6 + 2, 58, 6, K, step=1.1)); o.append(column('ふゆ殿', X - 13 - 6 * 10.6 + 3, 18, 6.4, K, step=1.05))
open(sys.argv[1] + '/n06-letter.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 88 92" width="1760" height="1840">{"".join(o)}</svg>')
