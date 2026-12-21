import re
import subprocess
import qrcode

# 啟動 cloudflared tunnel（使用 5500 port）
cmd = ["cloudflared", "tunnel", "--url", "http://localhost:5500"]
process = subprocess.Popen(
    cmd,
    stdout=subprocess.PIPE,
    stderr=subprocess.STDOUT,
    text=True,
    encoding="utf-8",
    errors="replace"
)

url_pattern = re.compile(r"https://[a-zA-Z0-9-]+\.trycloudflare\.com")
found = False

print("正在啟動 Cloudflare Tunnel，請稍候...")

try:
    for line in process.stdout:
        print(line, end="")
        if not found:
            match = url_pattern.search(line)
            if match:
                url = match.group(0)
                found = True
                print("\n" + "=" * 50)
                print(f"找到網址：{url}")
                print("請用手機掃描下方 QR Code 開啟：")
                print("=" * 50 + "\n")

                # 在終端機直接印出 QR Code
                qr = qrcode.QRCode(border=2)
                qr.add_data(url)
                qr.make(fit=True)
                qr.print_ascii(invert=True)
                print("\n(按 Ctrl + C 可關閉 Tunnel)\n")

    process.wait()
except KeyboardInterrupt:
    print("\n正在關閉 Cloudflare Tunnel...")
    process.terminate()