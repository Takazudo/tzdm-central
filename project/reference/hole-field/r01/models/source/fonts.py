from fontTools.ttLib import TTFont
from pathlib import Path
for file,w,short in [('barlow-condensed',600,'silk'),('barlow-condensed',700,'head'),('ibm-plex-mono',500,'mono'),('space-grotesk',500,'regular'),('space-grotesk',700,'bold')]:
    src=Path('node_modules/@fontsource')/file/'files'/f'{file}-latin-{w}-normal.woff2'
    font = TTFont(src)
    font.flavor=None
    font.save('gen/'+short+'.ttf')
    Path('gen/'+short+'.woff2').write_bytes(src.read_bytes())
