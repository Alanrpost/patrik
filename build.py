# Собирает index.html из template.html, вставляя картинку и звуки внутрь файла.
import base64
def u(p, m): return 'data:' + m + ';base64,' + base64.b64encode(open(p, 'rb').read()).decode()
h = open('template.html', encoding='utf-8').read()
h = (h.replace('__IMG__', u('patrik.webp', 'image/webp'))
      .replace('__PATRIK__', u('patrik.mp3', 'audio/mpeg'))
      .replace('__KAPUSTOCHKA__', u('kapustochka.mp3', 'audio/mpeg')))
open('index.html', 'w', encoding='utf-8', newline='\n').write(h)
