from pathlib import Path
import struct
from PIL import Image
root = Path(__file__).resolve().parents[2]
assets = root / 'flutter/assets'
icon = Image.open(assets / 'icon.png').convert('RGBA')
assert icon.size == (256, 256)
logo = Image.open(assets / 'infolyne-brand.jpg')
logo.verify()
assert logo.width > logo.height
for path in [root / 'flutter/windows/runner/resources/app_icon.ico', root / 'res/icon.ico', assets / 'icon.ico']:
    icon.save(path, format='ICO', sizes=[(n,n) for n in (16,24,32,48,64,128,256)])
    with path.open('rb') as f:
        reserved, kind, count = struct.unpack('<HHH', f.read(6))
        assert (reserved, kind) == (0,1) and count >= 6
    print('Verified INFOLYNE icon:', path.relative_to(root))
icon.save(root / 'res/icon.png')
print('Verified INFOLYNE logo:', logo.size)
