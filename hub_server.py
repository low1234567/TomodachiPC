import http.server
import json
import os
import shutil
import subprocess
import tempfile
import threading
import urllib.parse
import urllib.request
import webbrowser
import zipfile

current_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(current_dir)

GITHUB_URL = 'https://github.com'
GITHUB_OWNER = 'SwitchRECOMP-Dev'
GITHUB_REPO = 'Switch2RECOMP'
USER_AGENT = 'TomodachiPC'


def github_get(url):
    req = urllib.request.Request(url, headers={'User-Agent': USER_AGENT})
    return urllib.request.urlopen(req, timeout=30)


DEFAULT_CONFIG = {
    "title": "Tomodachi Life: Living the Dream",
    "data_path": "",
    "exe_path": "TomodachiLife.exe",
    "blur": 28,
    "particles": True,
    "sound": True,
    "tint": "island",
}


def load_config():
    config = dict(DEFAULT_CONFIG)
    write_defaults = False
    if os.path.exists("tomodachi_config.json"):
        try:
            with open("tomodachi_config.json", "r") as f:
                data = json.load(f)
            if isinstance(data, dict):
                config.update(data)
            else:
                write_defaults = True
        except Exception:
            write_defaults = True
    else:
        write_defaults = True
    if write_defaults:
        try:
            save_config(config)
        except Exception:
            pass
    return config


def save_config(config):
    with open("tomodachi_config.json", "w") as f:
        json.dump(config, f)


def download_recomp():
    fd, temp_zip = tempfile.mkstemp(prefix='switch2recomp_', suffix='.zip')
    os.close(fd)
    try:
        zip_url = None
        try:
            api_host = "api." + "github.com"
            api_url = f"https://{api_host}/repos/SwitchRECOMP-Dev/Switch2RECOMP/releases/latest"
            with github_get(api_url) as resp:
                release_data = json.load(resp)
            for asset in release_data.get("assets", []):
                name = asset.get("name", "")
                if name.lower().endswith("-windows-x64.zip"):
                    zip_url = asset.get("browser_download_url", "")
                    break
        except Exception:
            zip_url = None

        if not zip_url:
            web_host = "github.com"
            fallback_zip = f"https://{web_host}/SwitchRECOMP-Dev/Switch2RECOMP/releases/download/v0.4.1/Switch2Recomp-0.4.1-windows-x64.zip"
            zip_url = fallback_zip

        try:
            with github_get(zip_url) as resp, open(temp_zip, 'wb') as out:
                shutil.copyfileobj(resp, out)

            target = os.getcwd()
            with zipfile.ZipFile(temp_zip, 'r') as zf:
                zf.extractall(target)

            # Flatten a top-level Switch2Recomp/ wrapper so SwitchRecomp.exe
            # lands directly in os.getcwd().
            for name in os.listdir(target):
                candidate = os.path.join(target, name)
                if (not os.path.isdir(candidate)
                        or not name.lower().startswith('switch2recomp')
                        or not os.path.exists(os.path.join(candidate, 'SwitchRecomp.exe'))):
                    continue
                for inner in os.listdir(candidate):
                    src = os.path.join(candidate, inner)
                    dst = os.path.join(target, inner)
                    if os.path.isdir(src):
                        shutil.copytree(src, dst, dirs_exist_ok=True)
                    else:
                        shutil.copy2(src, dst)
                shutil.rmtree(candidate, ignore_errors=True)

            if not os.path.exists("SwitchRecomp.exe"):
                raise RuntimeError("SwitchRecomp.exe not found after extracting release zip")
        except Exception:
            webbrowser.open(GITHUB_URL + "/SwitchRECOMP-Dev/Switch2RECOMP/releases/latest")
            return {'status': 'browser_opened'}

        return {'status': 'installed'}
    finally:
        if os.path.exists(temp_zip):
            os.remove(temp_zip)


class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        parsed_path = urllib.parse.urlparse(self.path)
        if parsed_path.path in ('/', '/ps5_launcher.html'):
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            with open('ps5_launcher.html', 'rb') as f:
                self.wfile.write(f.read())
            return
        
        if parsed_path.path == '/api':
            query_params = urllib.parse.parse_qs(parsed_path.query)
            cmd = query_params.get('cmd', [''])[0]
            
            if cmd == 'status':
                config = load_config()
                config['ready'] = os.path.exists('TomodachiLife.exe')
                config['recomp_installed'] = os.path.exists('SwitchRecomp.exe')
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps(config).encode())
                return
            
            if cmd == 'pick_folder':
                result = subprocess.check_output(['powershell', '-Command', 'Add-Type -Assembly System.Windows.Forms; $f = New-Object System.Windows.Forms.FolderBrowserDialog; $f.TopMost = $true; $f.ShowDialog(); $f.SelectedPath'], shell=True)
                folder = result.decode().strip()
                config = load_config()
                config['data_path'] = folder
                save_config(config)
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps({'status': 'picked', 'path': folder}).encode())
                return
            
            if cmd == 'download_recomp':
                result = download_recomp()
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps(result).encode())
                return
            
            if cmd == 'build':
                subprocess.Popen(['SwitchRecomp.exe'])
                self.send_response(200)
                self.end_headers()
                return
            
            if cmd == 'play':
                if os.path.exists('TomodachiLife.exe'):
                    subprocess.Popen(['TomodachiLife.exe'])
                else:
                    subprocess.Popen(['SwitchRecomp.exe'])
                self.send_response(200)
                self.end_headers()
                return
            
            if cmd == 'open_dir':
                if os.path.exists('TomodachiLife_data'):
                    os.startfile('TomodachiLife_data')
                else:
                    os.startfile('.')
                self.send_response(200)
                self.end_headers()
                return
            
            if cmd == 'settings':
                params = urllib.parse.parse_qs(self.rfile.read(int(self.headers['Content-Length'])))
                config = load_config()
                config['blur'] = int(params.get('blur', [config['blur']])[0])
                config['particles'] = params.get('particles', [config['particles']])[0] == 'true'
                config['sound'] = params.get('sound', [config['sound']])[0] == 'true'
                config['tint'] = params.get('tint', [config['tint']])[0]
                save_config(config)
                self.send_response(200)
                self.end_headers()
                return
            
            if cmd == 'quit':
                self.send_response(200)
                self.end_headers()
                threading.Timer(0.2, lambda: os._exit(0)).start()
                return
            
            self.send_response(404)
            self.end_headers()
            return
        
        self.send_response(404)
        self.end_headers()

config = load_config()

server = http.server.ThreadingHTTPServer(('localhost', 0), Handler)
port = server.server_port

app_url = f'--app=http://localhost:{port}/ps5_launcher.html'
browser_candidates = [
    os.path.join(os.environ.get('ProgramFiles(x86)', ''), r'Microsoft\Edge\Application\msedge.exe'),
    os.path.join(os.environ.get('ProgramFiles', ''), r'Microsoft\Edge\Application\msedge.exe'),
    os.path.join(os.environ.get('ProgramFiles', ''), r'Google\Chrome\Application\chrome.exe'),
    os.path.join(os.environ.get('ProgramFiles(x86)', ''), r'Google\Chrome\Application\chrome.exe'),
    shutil.which('msedge.exe'),
    shutil.which('chrome.exe'),
]
browser = next((p for p in browser_candidates if p and os.path.exists(p)), None)
if browser:
    subprocess.Popen([browser, app_url, '--start-maximized'])
else:
    print('No Edge/Chrome browser found; open ' + f'http://localhost:{port}/ps5_launcher.html')

server.serve_forever()