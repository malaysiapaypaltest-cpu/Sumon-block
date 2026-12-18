BEAST NUMBER - VPS Ready Bundle (With APIs Pre-Configured)
==========================================================

1. Upload and unzip this archive on your Ubuntu/Debian VPS:
   unzip beast-number-vps-with-api.zip -d beast-number
   cd beast-number

2. Start the bot directly (d.bin already contains your Main Bot + Forwarder Bots):
   python3 -u bot.py

3. Keep it running 24/7 in the background (screen / tmux / systemd):
   chmod +x run.sh && nohup ./run.sh > bot.log 2>&1 &

Requirements: Python 3.9+ (uses Python standard library only, no pip install needed).
