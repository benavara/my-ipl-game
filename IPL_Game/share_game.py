from pyngrok import ngrok

# PASTE YOUR TOKEN HERE (Inside the quotes)
ngrok.set_auth_token("3CLVo324aCx27PsQu495V3YoSNx_59JQ7VtSos8Q225dUKTqH")

# Open a tunnel on port 5000
public_url = ngrok.connect(5000).public_url
print("🚀 GAME IS LIVE GLOBALLY!")
print(f"Share this link with your friends: {public_url}")

# Keep the tunnel open
import time
while True:
    time.sleep(1)