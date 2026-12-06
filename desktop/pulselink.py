import http.server, json, socket, threading, secrets, time
import tkinter as tk
from tkinter import ttk, messagebox

PORT = 8765
PATTERNS = {
    "Kısa çift": [100, 100, 100, 600],
    "Kalp atışı": [120, 100, 220, 700],
    "Hızlı nabız": [70, 70, 70, 70, 70, 500],
    "Uzun titreşim": [650, 350],
    "Dalga": [80, 80, 160, 80, 300, 500],
    "SOS": [100, 100, 100, 100, 100, 300, 300, 100, 300, 100, 300, 300, 100, 100, 100, 100, 100, 700],
}
STATE = {"code": f"{secrets.randbelow(900000)+100000}", "pattern": PATTERNS["Kısa çift"],
         "running": False, "revision": 0, "label": "Kısa çift"}

def local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80)); return s.getsockname()[0]
    except OSError: return "127.0.0.1"
    finally: s.close()

class Handler(http.server.BaseHTTPRequestHandler):
    def log_message(self, *_): pass
    def send_json(self, obj):
        data = json.dumps(obj).encode()
        self.send_response(200); self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data))); self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers(); self.wfile.write(data)
    def do_GET(self):
        if self.path.startswith("/state"):
            self.send_json({k:v for k,v in STATE.items() if k != "code"} | {"server":"PulseLink"})
        else: self.send_json({"ok":True,"app":"PulseLink"})
    def do_POST(self):
        try: body=json.loads(self.rfile.read(int(self.headers.get("Content-Length",0)) or 0) or b"{}")
        except Exception: body={}
        if body.get("code") != STATE["code"]:
            self.send_response(403); self.end_headers(); return
        action=body.get("action")
        if action=="stop": STATE["running"]=False
        elif action=="start": STATE["running"]=True
        elif action=="pattern" and isinstance(body.get("pattern"),list):
            p=[max(20,min(2000,int(x))) for x in body["pattern"][:40]]
            if p: STATE["pattern"]=p; STATE["label"]=str(body.get("label","Özel şema"))[:40]
        STATE["revision"] += 1
        self.send_json({"ok":True})

class App:
    def __init__(self, root):
        self.root=root; root.title("PulseLink"); root.geometry("620x520"); root.minsize(560,480)
        root.configure(bg="#10131d")
        style=ttk.Style(); style.theme_use("clam")
        style.configure("TFrame",background="#10131d"); style.configure("TLabel",background="#10131d",foreground="#edf1ff",font=("Segoe UI",10))
        style.configure("Title.TLabel",font=("Segoe UI",25,"bold"),foreground="#8be9fd")
        style.configure("TButton",font=("Segoe UI",10),padding=8)
        style.configure("TCombobox",padding=6)
        frame=ttk.Frame(root,padding=22); frame.pack(fill="both",expand=True)
        ttk.Label(frame,text="PulseLink",style="Title.TLabel").pack(anchor="w")
        ttk.Label(frame,text="PC → Android Haptic Controller").pack(anchor="w",pady=(0,18))
        self.ip=local_ip()
        self.conn=ttk.Label(frame,text=f"Telefon bağlantı adresi: http://{self.ip}:{PORT}")
        self.conn.pack(anchor="w",pady=3)
        ttk.Label(frame,text=f"Eşleştirme kodu: {STATE['code']}",font=("Segoe UI",14,"bold")).pack(anchor="w",pady=(0,18))
        ttk.Label(frame,text="Titreşim şeması").pack(anchor="w")
        self.choice=tk.StringVar(value="Kısa çift")
        ttk.Combobox(frame,textvariable=self.choice,values=list(PATTERNS),state="readonly").pack(fill="x",pady=6)
        buttons=ttk.Frame(frame); buttons.pack(fill="x",pady=12)
        ttk.Button(buttons,text="▶ Başlat ve tekrarla",command=self.start).pack(side="left",expand=True,fill="x",padx=(0,5))
        ttk.Button(buttons,text="■ Durdur",command=self.stop).pack(side="left",expand=True,fill="x",padx=(5,0))
        ttk.Label(frame,text="Durum").pack(anchor="w",pady=(18,4))
        self.status=ttk.Label(frame,text="Hazır — telefon eşleştirmesi bekleniyor")
        self.status.pack(anchor="w")
        ttk.Separator(frame).pack(fill="x",pady=18)
        ttk.Label(frame,text="Sonraki geliştirme: bilgisayar sesini analiz ederek bas, orta ve tiz frekanslarına göre titreşim üretmek.").pack(anchor="w")
        ttk.Label(frame,text="Not: Telefon ve bilgisayar aynı Wi-Fi ağında olmalı.").pack(anchor="w",pady=8)
        threading.Thread(target=lambda:http.server.ThreadingHTTPServer(("0.0.0.0",PORT),Handler).serve_forever(),daemon=True).start()
        self.refresh()
    def start(self):
        name=self.choice.get(); STATE.update(pattern=PATTERNS[name],label=name,running=True); STATE["revision"]+=1
        self.status.config(text=f"Çalışıyor: {name} — durdurana kadar tekrar")
    def stop(self):
        STATE["running"]=False; STATE["revision"]+=1; self.status.config(text="Durduruldu")
    def refresh(self):
        self.root.after(1000,self.refresh)

if __name__=="__main__":
    r=tk.Tk(); App(r); r.mainloop()
