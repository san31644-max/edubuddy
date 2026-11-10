"""Export every Xcode AppIcon size from the approved, unchanged logo source."""
from pathlib import Path
from decimal import Decimal
import argparse,json,shutil,datetime
from PIL import Image

root=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser()
parser.add_argument('--source',default='logo/ChatGPT Image Aug 9, 2026, 01_41_44 PM.png')
args=parser.parse_args()
source=(root/args.source).resolve()
target=root/'ios/KEducation/Assets.xcassets/AppIcon.appiconset'
catalog=json.loads((target/'Contents.json').read_text(encoding='utf-8'))
image=Image.open(source)
if image.width!=image.height:raise ValueError('The approved source must be square; no cropping is performed.')
if 'A' in image.getbands() and image.getchannel('A').getextrema()!=(255,255):
    raise ValueError('The icon source must have an opaque background.')
image=image.convert('RGB')
backup=root/'.tmp'/('ios-icons-before-'+datetime.datetime.now().strftime('%Y%m%d-%H%M%S'))
backup.mkdir(parents=True)
for entry in catalog['images']:
    path=target/entry['filename']
    if path.exists():shutil.copy2(path,backup/path.name)
    scale=Decimal(entry['scale'].removesuffix('x'))
    w,h=(int(Decimal(n)*scale) for n in entry['size'].split('x'))
    image.resize((w,h),Image.Resampling.LANCZOS).save(path,format='PNG',optimize=True)
for entry in catalog['images']:
    scale=Decimal(entry['scale'].removesuffix('x'))
    expected=tuple(int(Decimal(n)*scale) for n in entry['size'].split('x'))
    with Image.open(target/entry['filename']) as output:
        if output.size!=expected or output.mode!='RGB':raise RuntimeError('Invalid exported icon: '+entry['filename'])
print(f'Exported and verified {len(catalog["images"])} opaque RGB icons. Marketing icon: 1024 x 1024. Original logo unchanged.')
