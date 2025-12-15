from flask import Flask, request, jsonify
import time

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({'status': 'ok', 'service': 'dingtalk-bot'})

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.json
    content = data.get('text', {}).get('content', '').lower()
    
    if content == 'help':
        reply = "🤖 命令: help, ping, time, echo <消息>"
    elif content == 'ping':
        reply = '🏓 Pong from Railway!'
    elif content == 'time':
        reply = f'⏰ {time.strftime("%Y-%m-%d %H:%M:%S")}'
    elif content.startswith('echo '):
        reply = f'📢 {content[5:]}'
    else:
        reply = f'收到: {content}'
    
    response = {'msgtype': 'text', 'text': {'content': reply}}
    return jsonify(response)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
