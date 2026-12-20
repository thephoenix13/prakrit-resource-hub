"""Make print-ready customer cards and a desk plaque for one pharmacy.

Usage:
  python make_collateral.py --name "Sai Medicals" --code SAI01 [--phone "+91 98765 43210"] [--url https://prakrit.ai] [--out out_dir]

Needs: pip install segno, and Microsoft Edge or Google Chrome for the PDF step.
Output (in --out, default ./out/<code>/):
  card-front.pdf   1 page, 96 x 60 mm (90 x 54 mm card + 3 mm bleed). Print 100.
  card-backs.pdf   4 pages = 4 tip backs (medicine safety, heart, sugar care, everyday wellbeing).
  cards.pdf        2 pages = front + the default back (everyday wellbeing), for duplex printing or review.
  (To add back designs, add entries to TIP_SETS. Each entry makes one more page in card-backs.pdf.)
  plaque.html / plaque.pdf  108 x 158 mm (102 x 152 mm, 4 x 6 in + 3 mm bleed). Print 1.

The QR opens a URL (default https://prakrit.ai). --code only names the output folder for now.
When a pharmacy-specific link exists, pass it with --url (for example https://prakrit.ai/p/SAI01).
"""
import argparse, html, os, shutil, subprocess, sys, urllib.parse
from pathlib import Path
import segno

PRAKRIT_WA = "919175840761"          # Prakrit WhatsApp number (digits only)
PRAKRIT_WA_PRETTY = "+91 91758 40761"
WEB = "prakrit.ai"

HEART = '<svg viewBox="0 0 512 512" fill="currentColor" class="ico"><path d="M320.2 243.8l-49.7 99.4c-6 12.1-23.4 11.7-28.9-.6l-56.9-126.3-30 71.7H60.6l182.5 186.5c7.1 7.3 18.6 7.3 25.7 0L451.4 288H342.3l-22.1-44.2zM473.7 73.9l-2.4-2.5c-51.5-52.6-135.8-52.6-187.4 0L256 100l-27.9-28.5c-51.5-52.7-135.9-52.7-187.4 0l-2.4 2.4C-10.4 123.7-12.5 203 31 256h102.4l35.9-86.2c5.4-12.9 23.6-13.2 29.4-.4l58.2 129.3 49-97.9c5.9-11.8 22.7-11.8 28.6 0l27.6 55.2H481c43.5-53 41.4-132.3-7.3-182.1z"/></svg>'

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600;9..40,700;9..40,800&family=Source+Serif+4:opsz,wght@8..60,600;8..60,700&display=swap" rel="stylesheet">'

BASE_CSS = """
:root{--forest:#0d3b2e;--forest-900:#061f18;--green:#145040;--mint:#3da07f;--mint-100:#d6f0e7;--mint-50:#edf8f3;--terra:#c85b2a;--sand:#f6f4f0;--ink:#1a1714;--muted:#5f594f;--line:#e3ded4}
*{margin:0;padding:0;box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}
html,body{background:#d9d5cc}
body{font-family:"DM Sans","Segoe UI",Arial,sans-serif;color:var(--ink);-webkit-font-smoothing:antialiased}
.ico{width:1em;height:1em;vertical-align:-.125em;flex:none}
.wm{font-weight:800;letter-spacing:-.02em;display:flex;align-items:center;gap:1.6mm}
.wm .dot{color:var(--mint)}
.qr{background:#fff;border-radius:2mm;display:block}
.qr img{display:block;width:100%;height:100%}
"""

QR_URL = "https://prakrit.ai"

def qr_uri(code):
    url = QR_URL
    return segno.make(url, error="m").svg_data_uri(scale=12, dark="#0d3b2e", light="#ffffff", border=1), url

GOLD="#d9b97a"; GOLD_DK="#9a7425"; IVORY="#faf6ec"

CARD_CSS = """
@page{size:96mm 60mm;margin:0}
@media screen{body{padding:10px} .card{margin:0 auto 12px;box-shadow:0 4px 16px rgba(0,0,0,.2)}}
.card{width:96mm;height:60mm;position:relative;overflow:hidden;page-break-after:always;break-after:page}
.card:last-child{page-break-after:auto;break-after:auto}
.frame{position:absolute;inset:4.6mm;border:.22mm solid GOLDX;border-radius:1.2mm}
.c{position:absolute;inset:7.4mm}
.front{background:radial-gradient(80% 110% at 96% 0%,rgba(61,160,127,.30),rgba(61,160,127,0) 60%),linear-gradient(140deg,#0d3b2e,#061f18);color:#fff}
.front .frame{--g:GOLDX}
.front .wm{font-size:3.8mm}
.front .wm .dot{color:GOLDX}
.front .nm{position:absolute;right:0;top:.6mm;font-size:1.95mm;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:GOLDX;max-width:36mm;text-align:right;line-height:1.3}
.front h1{font-family:"Source Serif 4",Georgia,serif;font-weight:600;font-size:4.5mm;line-height:1.16;margin-top:4mm;max-width:52mm}
.front h1 em{font-style:normal;color:GOLDX}
.front .sub{font-size:2.3mm;line-height:1.42;color:var(--mint-100);margin-top:1.8mm;max-width:47mm}
.plate{position:absolute;right:0;top:6.4mm;width:25.6mm;text-align:center}
.plate .qr{width:25.6mm;height:25.6mm;border-radius:1.4mm;padding:0;border:.35mm solid GOLDX;background:#fff}
.plate b{display:block;font-size:2.2mm;margin-top:1.4mm;letter-spacing:.14em;text-transform:uppercase;color:GOLDX}
.steps3{position:absolute;left:0;right:0;bottom:3.6mm;display:flex;border-top:.2mm solid rgba(217,185,122,.55);padding-top:1.7mm}
.steps3 div{flex:1;font-size:2.05mm;line-height:1.3;color:#fff;padding:0 2mm;border-left:.2mm solid rgba(217,185,122,.4)}
.steps3 div:first-child{padding-left:0;border-left:0}
.steps3 div:last-child{flex:1.55}
.steps3 i{font-family:"Source Serif 4",Georgia,serif;font-style:normal;font-weight:700;color:GOLDX;font-size:2.8mm;margin-right:1mm}
.consent{position:absolute;left:0;right:0;bottom:0;font-size:1.8mm;color:var(--mint-100);opacity:.85;letter-spacing:.02em}
.back{background:IVORYX;color:var(--ink)}
.back .frame{border-color:GOLDDK}
.back .tp{display:flex;justify-content:space-between;align-items:center}
.back .keep{font-size:1.95mm;font-weight:800;letter-spacing:.18em;text-transform:uppercase;color:GOLDDK}
.back .wm{font-size:2.9mm;color:var(--forest)}
.back .wm .dot{color:GOLDDK}
.back h2{font-family:"Source Serif 4",Georgia,serif;font-weight:600;font-size:4.3mm;line-height:1.1;color:var(--forest);margin-top:1.6mm}
.back h2 em{font-style:normal;color:GOLDDK}
.tips{margin-top:2.2mm;display:grid;grid-template-columns:1fr 1fr;column-gap:4mm;row-gap:1.55mm}
.tip{display:flex;gap:1.7mm;align-items:flex-start;font-size:2.2mm;line-height:1.3;color:#3a3630}
.tip i{flex:none;width:3.5mm;height:3.5mm;border-radius:50%;background:var(--forest);color:GOLDX;font-style:normal;font-weight:700;font-size:1.9mm;display:grid;place-items:center;margin-top:.1mm}
.tip b{color:var(--forest);font-weight:700}
.back .bot{position:absolute;left:0;right:0;bottom:0;display:flex;justify-content:space-between;align-items:flex-end;gap:3mm;border-top:.2mm solid rgba(154,116,37,.45);padding-top:1.3mm}
.back .who{font-size:2.3mm;font-weight:700;color:var(--forest);line-height:1.25}
.back .ph{font-size:2mm;color:var(--muted);font-weight:500}
.back .fine{font-size:1.65mm;line-height:1.3;color:var(--muted);max-width:41mm;text-align:right}
""".replace("GOLDX",GOLD).replace("GOLDDK",GOLD_DK).replace("IVORYX",IVORY)

TIP_SETS = [
 ("Medicine safety,", "six habits", [
  ("Take it as prescribed.", "Same dose, same time."),
  ("Finish the course", "unless your doctor says stop."),
  ("Store cool and dry,", "away from sunlight."),
  ("Check the expiry date", "before every strip."),
  ("Never share", "your medicines."),
  ("Carry a list", "of all you take. Show every doctor.")]),
 ("A healthier heart,", "daily", [
  ("Go easy on salt.", "Around one teaspoon a day, at most."),
  ("Walk 30 minutes", "on most days."),
  ("Do not skip BP tablets", "because you feel fine."),
  ("Check your BP", "as your doctor advises."),
  ("Avoid tobacco.", "Keep alcohol low."),
  ("Sleep 7 to 8 hours.", "It helps your heart.")]),
 ("Sugar care,", "made simple", [
  ("Take medicines", "at the same time each day."),
  ("Check your sugar", "as your doctor advises."),
  ("Fill half the plate", "with vegetables."),
  ("Walk 10 minutes", "after meals."),
  ("Look at your feet", "every day for cuts or sores."),
  ("Never skip", "a check-up or a refill.")]),
 ("Everyday wellbeing,", "small habits", [
  ("Sip water", "through the day."),
  ("Move for 30 minutes.", "Walking counts."),
  ("Sleep 7 to 8 hours", "at regular times."),
  ("Fruit and vegetables", "at most meals."),
  ("Breathe slowly", "for 5 minutes when stressed."),
  ("Get a yearly check-up,", "even when you feel well.")]),
]
DEFAULT_BACK = 3   # Everyday wellbeing: used in the combined cards.pdf

def _head(title, n):
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{title} - {n}</title>{FONTS}<style>{BASE_CSS}{CARD_CSS}</style></head><body>"""

def front_div(name, code):
    n = html.escape(name)
    uri, _ = qr_uri(code)
    return f"""<div class="card front"><div class="frame"></div><div class="c">
  <div class="wm">{HEART}<span>prakrit<span class="dot">.</span>ai</span></div>
  <div class="nm">{n}</div>
  <h1>Know your medicines.<br><em>Never miss a refill.</em></h1>
  <p class="sub">Understand what each medicine is for, in your language. Refill reminders on WhatsApp.</p>
  <div class="plate"><div class="qr"><img src="{uri}" alt="QR"></div></div>
  <div class="steps3"><div><i>1</i>Scan the code</div><div><i>2</i>Approve sharing</div><div><i>3</i>Understand your medicines</div></div>
  <div class="consent">Nothing is shared without your approval. Leave any time. No promotions.</div>
</div></div>"""

def back_div(name, phone, idx):
    n = html.escape(name)
    ph = f'<div class="ph">Refills and questions: {html.escape(phone)}</div>' if phone else '<div class="ph">Refills and questions? Just ask us.</div>'
    a, b, tips = TIP_SETS[idx]
    if True:
        items = "".join(f'<div class="tip"><i>{i+1}</i><div><b>{html.escape(x)}</b> {html.escape(y)}</div></div>' for i,(x,y) in enumerate(tips))
        return f"""<div class="card back"><div class="frame"></div><div class="c">
  <div class="tp"><div class="keep">Keep this card</div><div class="wm">{HEART}<span>prakrit<span class="dot">.</span>ai</span></div></div>
  <h2>{html.escape(a)} <em>{html.escape(b)}</em></h2>
  <div class="tips">{items}</div>
  <div class="bot"><div><div class="who">{n}</div>{ph}</div><div class="fine">General wellness information. It does not replace advice from your doctor or pharmacist.</div></div>
</div></div>"""

def card_front_html(name, code, phone):
    return _head("Prakrit card front", html.escape(name)) + front_div(name, code) + "</body></html>"

def card_backs_html(name, code, phone):
    return _head("Prakrit card backs", html.escape(name)) + "".join(back_div(name, phone, i) for i in range(len(TIP_SETS))) + "</body></html>"

def cards_html(name, code, phone):
    """Front + the default back, as a 2-page file for duplex printing or review."""
    return _head("Prakrit card", html.escape(name)) + front_div(name, code) + back_div(name, phone, DEFAULT_BACK) + "</body></html>"

def plaque_html(name, code, phone):
    n = html.escape(name); c = html.escape(code)
    uri, _ = qr_uri(code)
    ph = f'<div class="ph">{html.escape(phone)}</div>' if phone else ""
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Prakrit plaque - {n}</title>{FONTS}
<style>{BASE_CSS}
@page{{size:108mm 158mm;margin:0}}
@media screen{{body{{padding:10px}} .plaque{{margin:0 auto;box-shadow:0 4px 16px rgba(0,0,0,.2)}}}}
.plaque{{width:108mm;height:158mm;position:relative;overflow:hidden;background:#fff}}
.top{{background:radial-gradient(90% 120% at 95% 0%,rgba(61,160,127,.38),rgba(61,160,127,0) 60%),linear-gradient(135deg,var(--forest),var(--forest-900));color:#fff;padding:6mm 8mm 10mm}}
.top .row{{display:flex;justify-content:space-between;align-items:center}}
.top .wm{{font-size:5mm}}
.top .for{{font-size:2.5mm;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--mint-100);border:.25mm solid rgba(214,240,231,.45);border-radius:99mm;padding:1mm 3mm}}
.top h1{{font-family:"Source Serif 4",Georgia,serif;font-weight:600;font-size:8.4mm;line-height:1.12;margin-top:6mm}}
.top h1 em{{font-style:normal;color:#f0a37c}}
.top p{{font-size:3.4mm;line-height:1.4;color:var(--mint-100);margin-top:2.6mm}}
.qrbox{{margin:-6mm 8mm 0;position:relative;background:#fff;border:.3mm solid var(--line);border-radius:3mm;box-shadow:0 1.2mm 4mm rgba(13,59,46,.14);padding:4mm;display:flex;gap:4mm;align-items:center}}
.qrbox .qr{{width:31mm;height:31mm;flex:none;border-radius:0}}
.qrbox b{{display:block;font-size:4.4mm;color:var(--forest);line-height:1.15}}
.qrbox p{{font-size:3mm;line-height:1.4;color:var(--muted);margin-top:1.6mm}}
.qrbox .code{{margin-top:2mm;display:inline-block;background:var(--mint-50);border:.25mm solid var(--mint-100);color:var(--forest);font-weight:800;font-size:3.4mm;border-radius:1.6mm;padding:1mm 2.4mm}}
.pts{{margin:4mm 8mm 0;display:grid;grid-template-columns:repeat(3,1fr);gap:2.4mm}}
.pt{{background:var(--sand);border-radius:2.4mm;padding:2.8mm 2.6mm}}
.pt i{{display:grid;place-items:center;width:6.2mm;height:6.2mm;border-radius:50%;background:var(--green);color:#fff;font-size:3.2mm;margin-bottom:1.6mm}}
.pt b{{display:block;font-size:3mm;color:var(--forest);line-height:1.2}}
.pt p{{font-size:2.4mm;line-height:1.35;color:var(--muted);margin-top:.6mm}}
.promise{{margin:3.5mm 8mm 0;font-size:2.5mm;line-height:1.4;color:var(--muted);text-align:center}}
.promise b{{color:var(--terra)}}
.bottom{{position:absolute;left:0;right:0;bottom:0;background:var(--forest);color:#fff;padding:3.6mm 8mm 6mm;display:flex;justify-content:space-between;align-items:center}}
.bottom .who{{font-size:3.6mm;font-weight:700;line-height:1.2}}
.bottom .ph{{font-size:2.6mm;color:var(--mint-100)}}
.bottom .web{{font-size:3.2mm;color:var(--mint-100);font-weight:600}}
</style></head><body>
<div class="plaque">
  <div class="top">
    <div class="row"><div class="wm">{HEART}<span>prakrit<span class="dot">.</span>ai</span></div><div class="for">Customer health companion</div></div>
    <h1>Know your medicines. <em>Never miss a refill.</em></h1>
    <p>Prakrit explains each medicine on your prescription in plain language and sends refill reminders on WhatsApp.</p>
  </div>
  <div class="qrbox"><div class="qr"><img src="{uri}" alt="QR"></div>
    <div><b>Scan to join {n}</b><p>Or open this link on your phone:</p><span class="code">{WEB}</span></div></div>
  <div class="pts">
    <div class="pt"><i>&#128138;</i><b>Medicines explained</b><p>What each one is for, in plain words.</p></div>
    <div class="pt"><i>&#128276;</i><b>Refill reminders</b><p>On WhatsApp, before you run out.</p></div>
    <div class="pt"><i>&#128172;</i><b>Your language</b><p>16 languages supported.</p></div>
  </div>
  <div class="promise"><b>Your choice, always.</b> Nothing is shared without your approval. Leave any time. No promotions. Explanations support your pharmacist or doctor, not replace them.</div>
  <div class="bottom"><div><div class="who">{n}</div>{ph}</div><div class="web">{WEB}</div></div>
</div>
</body></html>"""

def find_browser():
    for p in [r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
              r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
              r"C:\Program Files\Google\Chrome\Application\chrome.exe",
              shutil.which("msedge") or "", shutil.which("chrome") or "", shutil.which("google-chrome") or ""]:
        if p and os.path.exists(p): return p
    sys.exit("No Edge or Chrome found for PDF export.")

def to_pdf(browser, html_path, pdf_path):
    subprocess.run([browser, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                    "--virtual-time-budget=8000", f"--print-to-pdf={pdf_path}", html_path.as_uri()],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--name", required=True); ap.add_argument("--code", required=True)
    ap.add_argument("--phone", default=""); ap.add_argument("--out", default=""); ap.add_argument("--url", default="")
    a = ap.parse_args()
    global QR_URL
    if a.url: QR_URL = a.url
    out = Path(a.out) if a.out else Path(__file__).parent / "out" / a.code
    out.mkdir(parents=True, exist_ok=True)
    br = find_browser()
    for fn, builder in (("card-front", card_front_html), ("card-backs", card_backs_html), ("cards", cards_html), ("plaque", plaque_html)):
        h = out / f"{fn}.html"; h.write_text(builder(a.name, a.code, a.phone), encoding="utf-8")
        to_pdf(br, h.resolve(), (out / f"{fn}.pdf").resolve())
    print("QR link:", qr_uri(a.code)[1]); print("Wrote:", out)

if __name__ == "__main__":
    main()
