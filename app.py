from flask import Flask
from redis import Redis

app = Flask(__name__)
# connect to redis service using the hostname 'redis'
redis = Redis(host='redis', port=6379)

@app.route('/')
def hello():
    try:
        count = redis.incr('hits')
    except Exception as e:
        return f"Could not connect to Redis: {e}"
    return f"Hello! I have been seen {count} times.\n"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
