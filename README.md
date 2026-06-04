# Google Collector

This Flask app searches Google using SERP API and returns results to users.

## Deployment Options

### 1. Deploy on a public server

To make it accessible outside your LAN, deploy it on a public server or cloud provider such as:
- Heroku
- PythonAnywhere
- Render
- AWS EC2 / Lightsail
- DigitalOcean

The app already listens on all network interfaces by default.

### 2. Use Gunicorn

Install dependencies:

```bash
pip install -r requirements.txt
```

Run with Gunicorn:

```bash
gunicorn app2:app --bind 0.0.0.0:5000
```

### 3. Use a tunnel service for temporary public access

If you only need temporary outside access and do not want a server, use a tunneling service, e.g. `ngrok`:

```bash
ngrok http 5000
```

Then share the public `ngrok` URL with users.

## Notes

- Use `http://<server-ip>:5000` if you publish the app on a public server.
- If you stay on your own desktop, `http://10.129.192.195:5000` works only for devices on the same network.
- External access from the internet requires a publicly routable IP address or a cloud server.
