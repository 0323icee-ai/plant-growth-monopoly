"""產生《植物成長大富翁》八張不透露植物名稱的實體 QR 卡。需 qrcode==8.2。"""
from pathlib import Path
from html import escape
import qrcode
from qrcode.image.svg import SvgPathImage

CARDS = [
    "PGM-QR-K7N2A9",
    "PGM-QR-X5D8R3",
    "PGM-QR-P9H4T6",
    "PGM-QR-M2Q7V5",
    "PGM-QR-C6L9B4",
    "PGM-QR-W8J3F2",
    "PGM-QR-R4Y6K8",
    "PGM-QR-T3P5Z7",
]
out = Path("cards")
out.mkdir(parents=True,exist_ok=True)
tiles=[]
for i,payload in enumerate(CARDS):
    qr=qrcode.QRCode(version=2,error_correction=qrcode.constants.ERROR_CORRECT_H,box_size=10,border=4)
    qr.add_data(payload); qr.make(fit=True)
    name=f"card-{i+1:02}.svg"
    qr.make_image(image_factory=SvgPathImage).save(out/name)
    tiles.append(f'<div class="tile"><div class="brand">植物成長大富翁</div><div class="cardno">神秘植物卡 {chr(65+i)}</div><img alt="植物卡 {chr(65+i)} 的 QR 碼" src="{name}"><p>掃碼開始培育</p></div>')
html="""<!doctype html><html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>植物成長大富翁｜八張 QR 植物卡</title><style>
*{box-sizing:border-box}body{margin:0;background:#eef4eb;font-family:system-ui,-apple-system,sans-serif;color:#193c30}
header{max-width:950px;padding:24px;margin:auto}h1{font-size:24px}p{line-height:1.65}
button{border:0;background:#216745;color:white;padding:12px 24px;border-radius:10px;font-size:16px;cursor:pointer}
.sheet{width:210mm;margin:10px auto 30px;background:white;padding:8mm;display:grid;grid-template-columns:repeat(2,1fr);gap:5mm}
.tile{border:2px solid #456c55;border-radius:12px;min-height:61mm;text-align:center;display:flex;flex-direction:column;align-items:center;justify-content:center;page-break-inside:avoid}
.brand{font-size:13px;color:#54725b}.cardno{font-size:18px;font-weight:800;letter-spacing:.04em;margin-top:2px}.tile img{height:39mm;width:39mm;object-fit:contain}.tile p{font-size:12px;margin:1px 0 3px}
@media(max-width:750px){.sheet{width:100%;padding:12px;gap:8px}.tile{min-height:160px}.tile img{height:110px;width:110px}.brand{font-size:11px}.cardno{font-size:15px}}
@media print{@page{size:A4;margin:0}body{background:white}header{display:none}.sheet{margin:0;width:210mm;height:297mm;padding:8mm;gap:5mm}.tile{min-height:60mm}}
</style></head><body><header><h1>植物成長大富翁｜8 張實體 QR 卡</h1>
<p>列印後剪成八張卡，背面不要標註植物名稱。八張 QR 代碼固定，但在遊戲中根據「日期＋老師宣布的局數」重新排列植物對應。四位玩家必須選同一局數，且抽不同卡，才能保證植物不重複。</p>
<button onclick="window.print()">列印八張 QR 植物卡</button><p>使用 A4 紙列印，建議 100% 比例。QR 是遊戲識別碼，不需要連網掃描，請由《植物成長大富翁》PWA 內的掃碼按鈕開啟相機。</p>
</header><div class="sheet">"""+''.join(tiles)+"""</div></body></html>"""
(out/"index.html").write_text(html,encoding="utf-8")
print("Generated",len(CARDS),"QR SVG cards and printable index")
