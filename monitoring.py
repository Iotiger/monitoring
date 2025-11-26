import socket
import requests
import schedule
import time

# Configuration
EC2_HOST = "ec2-18-117-10-36.us-east-2.compute.amazonaws.com"
PORT = 22
SLACK_WEBHOOK_URL = "https://hooks.slack.com/services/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"

def send_slack_message(message):
    payload = {"text": message}
    try:
        response = requests.post(SLACK_WEBHOOK_URL, json=payload)
        if response.status_code != 200:
            print(f"Slack notification failed: {response.text}")
    except Exception as e:
        print(f"Error sending Slack message: {e}")

def check_ec2():
    try:
        sock = socket.create_connection((EC2_HOST, PORT), timeout=5)
        sock.close()
        print(f"{EC2_HOST}:{PORT} is reachable.")
    except (socket.timeout, socket.error):
        print(f"{EC2_HOST}:{PORT} is NOT reachable!")
        send_slack_message(f"⚠️ EC2 server {EC2_HOST}:{PORT} is DOWN!")

# Schedule to run every 5 minutes
schedule.every(5).minutes.do(check_ec2)

print("Starting EC2 monitoring...")
while True:
    schedule.run_pending()
    time.sleep(1)
