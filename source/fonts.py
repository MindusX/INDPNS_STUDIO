from fontTools import subset
import sys
src='/usr/share/fonts/truetype/google-fonts/ofl/dmsans/DMSans[opsz,wght].ttf'
subset.main([src,'--unicodes=U+0020-007E,U+00A0-00FF,U+0152,U+0153,U+0178,U+2013,U+2014,U+2018,U+2019,U+201C,U+201D,U+2022,U+2026,U+20AC,U+202F,U+2122',
 '--layout-features=kern,liga,calt,tnum','--flavor=woff','--with-zopfli' if False else '--no-hinting','--output-file=static/assets/fonts/dmsans.woff'])
