"""Write fonts.css with the designer's web fonts embedded as data URIs, so a file:// page can use them."""
import base64, re, sys
src = '/home/user/Cozy-7/world-post-designer/css/fonts.css'
css = open(src, encoding='utf-8').read()
def repl(m):
    data = base64.b64encode(open('/home/user/Cozy-7/world-post-designer/fonts/' + m.group(1), 'rb').read()).decode()
    return "url('data:font/woff2;base64," + data + "')"
css = re.sub(r"url\('\.\./fonts/([^']+)'\)", repl, css)
open(sys.argv[1], 'w', encoding='utf-8').write(css)
print('fonts.css', len(css)//1024, 'KB')
