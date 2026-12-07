"""The UPduino documentation has moved to https://docs.tinyvision.ai/upduino.

Read the Docs runs this instead of Sphinx (see .readthedocs.yml). It writes one small page per old URL that sends
the reader, and search engines, to the same page on the new site, plus a 404 page that sends anything else to the
UPduino docs overview. The documentation sources stay in docs/source; the new site is built from them.

  python3 docs/rtd_redirects.py <output folder>
"""
import html, sys
from pathlib import Path

NEW = "https://docs.tinyvision.ai/upduino"
PAGES = {
    "features/specs.html": "https://docs.tinyvision.ai/upduino/specs",
    "getting_started/first_steps.html": "https://docs.tinyvision.ai/upduino/first-steps",
    "getting_started/tool_installation.html": "https://docs.tinyvision.ai/upduino/tool-installation",
    "getting_started/verilog_resources.html": "https://docs.tinyvision.ai/upduino/verilog-resources",
    "index.html": "https://docs.tinyvision.ai/upduino",
    "introduction/introduction.html": "https://docs.tinyvision.ai/upduino",
    "tutorials/adding_slave_select_to_fpga.html": "https://docs.tinyvision.ai/upduino",
    "tutorials/bank_voltages.html": "https://docs.tinyvision.ai/upduino/bank-voltages",
    "tutorials/blink_led.html": "https://docs.tinyvision.ai/upduino/blink-led",
    "tutorials/disconnect_tri_color_led.html": "https://docs.tinyvision.ai/upduino/rgb-led",
    "tutorials/fpga_sram_programming.html": "https://docs.tinyvision.ai/upduino/sram-programming",
    "tutorials/open_ocd.html": "https://docs.tinyvision.ai/upduino/open-ocd",
    "tutorials/oscillator.html": "https://docs.tinyvision.ai/upduino/oscillator",
    "tutorials/pmod.html": "https://docs.tinyvision.ai/upduino/pmod",
    "tutorials/qspi_flash.html": "https://docs.tinyvision.ai/upduino/qspi-flash",
    "tutorials/riscv.html": "https://docs.tinyvision.ai/upduino/riscv",
    "tutorials/tinyfpga.html": "https://docs.tinyvision.ai/upduino",
}

PAGE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>UPduino documentation has moved</title>
<link rel="canonical" href="{url}">
<meta http-equiv="refresh" content="0; url={url}">
<script>location.replace({js} + location.hash)</script>
</head><body>
<p>The UPduino documentation has moved to <a href="{url}">{url}</a>.</p>
</body></html>
"""


def page(url):
    return PAGE.format(url=html.escape(url), js='"' + url.replace("\\", "").replace('"', "") + '"')


def main(out):
    out = Path(out)
    for path, url in PAGES.items():
        f = out / path
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(page(url))
    (out / "404.html").write_text(page(NEW))
    print(len(PAGES), "redirect pages and a 404 page in", out)


if __name__ == "__main__":
    main(sys.argv[1])
