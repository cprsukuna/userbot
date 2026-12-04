# ═══════════════════════════════════════════════════════
#   ARYA USERBOT v11.3 — FULLY FIXED + ARYASPECIAL + MENU v3
#   File: Arya_part1.py
# ═══════════════════════════════════════════════════════
import subprocess, sys, os

REQUIRED_PIP = [
    "telethon", "tgcrypto", "yt-dlp", "pillow",
    "rlottie-python", "requests", "qrcode", "gTTS",
    "googlesearch-python", "cryptg",
]

def _sh(cmd):
    try:
        r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=600)
        return r.returncode, (r.stdout or "") + (r.stderr or "")
    except Exception as e:
        return 1, str(e)

def install_pip():
    print("\n📦 Installing packages...")
    for pkg in REQUIRED_PIP:
        name = pkg.split(">=")[0].split("==")[0]
        imp = {
            "telethon":"telethon","tgcrypto":"tgcrypto",
            "yt-dlp":"yt_dlp","pillow":"PIL","rlottie-python":"rlottie_python",
            "requests":"requests","qrcode":"qrcode","gTTS":"gtts",
            "googlesearch-python":"googlesearch","cryptg":"cryptg",
        }.get(name, name.replace("-","_"))
        try:
            __import__(imp); print(f"   ✓ {name}"); continue
        except ImportError: pass
        print(f"   ⏳ {pkg}...")
        rc, _ = _sh(f"{sys.executable} -m pip install --upgrade {pkg}")
        if rc != 0:
            _sh(f"{sys.executable} -m pip install --user --upgrade {pkg}")

def install_ffmpeg():
    print("\n🎬 Checking ffmpeg...")
    try:
        if subprocess.run(["ffmpeg","-version"],capture_output=True,timeout=5).returncode == 0:
            print("   ✓ ffmpeg"); return
    except: pass
    if os.path.exists("/usr/bin/apt"): _sh("sudo -n apt-get install -y ffmpeg 2>/dev/null || apt-get install -y ffmpeg 2>/dev/null")
    elif os.path.exists("/sbin/apk"): _sh("apk add --no-cache ffmpeg")
    elif os.path.exists("/usr/bin/dnf"): _sh("sudo -n dnf install -y ffmpeg 2>/dev/null || dnf install -y ffmpeg 2>/dev/null")
    try:
        ok = subprocess.run(["ffmpeg","-version"],capture_output=True,timeout=5).returncode == 0
        print(f"   {'✅ ffmpeg' if ok else '⚠️ ffmpeg missing'}")
    except: print("   ⚠️ ffmpeg missing")

if "--no-install" not in sys.argv:
    print("\n⚡ ARYA v11.3 — AUTO SETUP\n" + "="*40)
    install_pip(); install_ffmpeg()
    print("="*40 + "\n✅ Setup done\n")

# ═══════════════════════════════════════════════════════
#   IMPORTS
# ═══════════════════════════════════════════════════════
import ssl
ssl._create_default_https_context = ssl._create_unverified_context

import asyncio, json, glob, random, logging, time, re, math, base64
import itertools, gzip, tempfile, urllib.parse, urllib.request
import signal as _signal
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Set, Any
from io import BytesIO

import requests, qrcode
from gtts import gTTS

try:
    from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False

try:
    from rlottie_python import LottieAnimation
    HAS_RLOTTIE = True
except Exception:
    HAS_RLOTTIE = False
    LottieAnimation = None

from telethon import TelegramClient, events, functions, utils
from telethon.tl.functions.channels import InviteToChannelRequest, EditAdminRequest
from telethon.tl.functions.messages import AddChatUserRequest, EditChatAdminRequest, CreateChatRequest
from telethon.tl.functions.contacts import BlockRequest
from telethon.tl.functions.users import GetFullUserRequest
from telethon.tl.types import (
    ChatAdminRights, ChatBannedRights, ChannelParticipantsAdmins, PeerUser,
    InputPeerChannel, Channel, Chat, ReactionEmoji,
    DocumentAttributeFilename, DocumentAttributeSticker, InputStickerSetEmpty,
    DocumentAttributeVideo, DocumentAttributeImageSize, DialogFilter,
)
from telethon.errors import FloodWaitError, RPCError, MessageNotModifiedError

try:
    from googlesearch import search
    GOOGLE_SEARCH_AVAILABLE = True
except ImportError:
    GOOGLE_SEARCH_AVAILABLE = False

# ═══════════════════════════════════════════════════════
#   CONFIG ← apna data yahan
# ═══════════════════════════════════════════════════════
API_ID =31629262 
API_HASH = 'd42c2ddf8d858a0472b5699fe26ebb14'
PHONE = '+919872308407'

OWNER_ID = 8921622144 
ARYA_BOT_OWNER = 8921622144
DEFAULTUSER = "𓆩\\ 𝐀ʀʏᴀ𓆪 🇦🇱"

RAID_DELAY = 2

BOTS = [
"@SUKUNAFYTBOT",
"@SUKUNAFYT1BOT",
"@SUKUNAFYT2BOT",
"@SUKUNAFYT3BOT",
"@SUKUNAFYT4BOT",
"@SUKUNAFYT5BOT",
"@SUKUNAFYT6BOT",
"@SUKUNAFYT7BOT",
"@SUKUNAFYT8BOT",
"@SUKUNAFYT9BOT"
]

PROJECT_ROOT = Path(__file__).parent
DB_DIR = PROJECT_ROOT / "DB"
DB_DIR.mkdir(exist_ok=True)

SAFE_USERS_FILE      = DB_DIR / "safe_users.json"
AUTO_DELETE_FILE     = DB_DIR / "auto_delete.json"
DELETE_USERS_FILE    = DB_DIR / "delete_users.json"
AFK_USERS_FILE       = DB_DIR / "afk_users.json"
AFK_STATS_FILE       = DB_DIR / "afk_stats.json"
ADMIN_ONLY_FILE      = DB_DIR / "admin_only.json"
PM_DELETE_FILE       = DB_DIR / "pm_delete.json"
ASSISTANT_DB_FILE    = DB_DIR / "assistant_db.json"
BOT_LIST_FILE        = DB_DIR / "bot_list.json"
ADMINS_EXT_FILE      = DB_DIR / "admins_ext.json"
NOTES_EXT_FILE       = DB_DIR / "notes_ext.json"
SPAM_TEXTS_EXT_FILE  = DB_DIR / "spam_texts_ext.json"
SUDO_USERS_FILE      = DB_DIR / "sudo_users.json"

HOST_UPLOAD_DIR = PROJECT_ROOT / "hosted_files"
HOST_LOG_DIR    = PROJECT_ROOT / "host_logs"
MEDIA_CACHE_DIR = PROJECT_ROOT / "media_cache"
HOST_UPLOAD_DIR.mkdir(exist_ok=True)
HOST_LOG_DIR.mkdir(exist_ok=True)
MEDIA_CACHE_DIR.mkdir(exist_ok=True)

DEFAULT_PMPERMIT_PIC = "pic.jpg"
FONT_DIR = "fonts"
os.makedirs(FONT_DIR, exist_ok=True)

DENY_MSG = "𓆩💢𓆪 𓆩 𝐀𝚁𝚈𝙰 𝙾𝙽 𝐓𝙾𝙿 🕸️⃟𓆪 𓆩💢𓆪"

AFK_QUOTES = [
    "🚶‍♂️ Taking a break, be back soon!",
    "⏳ AFK - Away From the Keyboard momentarily.",
    "🔜 Stepped away, but I'll return shortly.",
    "👋 Gone for a moment, not forgotten.",
    "🌿 Taking a breather, back in a bit.",
]

HINDI_RAID_LIST1 = [
    "NABE RANDIKE BACHHE AUKAT NHI HETO APNI RANDI MAAKO LEKE AAYA MATH KAR HAHAHAHA KIDZ MADARCHOD",
    "MAA KAA BJSODAAA MADARXHODDDz TERI MARI HUUI MAAA KAA BHSODAAAz-TERI BEHENNNN KO CHODDDUUU",
    "BETE TU BAAP SE LEGA PANGA TERI MAAA KO CHOD DUNGA KARKE NANGA 💦💋",
    "CHAL BETA TUJHE MAAF KIA 🤣 ABB APNI GF KO BHEJ",
    "Kya Re Randike Cool Banega Tu Chal Ab Chud Apne Baap AryA Se",
]
HINDI_RAID_LIST3 = [
    "TᏒᎥᎥᎥᎥᎥᎥᎥᎥᎥ mᎪᎪᎪᎪᎪ ᏦᎥᎥᎥᎥᎥᎥ xhuҬҬҬҬҬҬҬ ᎶᎪᏒᎪᎪm hᎪᎪᎪᎥ ᏒᎪᏁᎠᎥ 🤣😂",
    "TERI BAHEN KI CHUT MEI APNA BADA SA LODA GHUSSA DUNGAA 🤩😳😳🔥",
]
ENGLISH_RAID   = ["{emoji} 𝐘ᴏ𝐔 𝐀ʀ𝐄 𝐁ᴏ𝐑ɴ 𝐅ʀ𝐎ᴍ 𝐀 𝐋ᴏᴏ𝐒ᴇ 𝐕ᴀ𝐆ɪɴ𝐀💔 {emoji}"]
FLIRTHIN_RAID  = ["{emoji} 🦋 ᴍᴇʀɪ 𝐃𝐔𝐍𝐈𝐘𝐀 ᴛᴜᴍ sᴇ sʜᴜʀᴜ ᴛᴜᴍ ᴘᴇ ᴋʜᴀᴛᴀᴍ 💘 {emoji}"]
FLIRTENG_RAID  = ["{emoji} 𝙄 ᴅᴏꪀ'𝓽 𝙣ꫀꫀᴅ tᖾꫀ 𝙬ᖾꪮꪶꫀ 𝙬ꪮ𝙍ꪶᴅ🎀 {emoji}"]

ROTATING_EMOJIS = itertools.cycle([
    "❤️","🧡","💛","💚","💙","💜","🖤","🤍","🤎","💔","❤️‍🔥","❤️‍🩹","❣️",
    "💕","💞","💓","💗","💖","💘","💝","💟","♥","🩷","🩵","🩶","😽","😻",
    "💋","🙌","🙀","🤭","😍","🥰","😘","😊","🤗","🫶","🫣","🫠","🥹","🤌",
    "🫨","🙈","🐣","🦋","🕊","🍁","🍄","🌷","🌹","🥀","🌻","🌼","🌸","🌺",
])

SAFE_ADD_DELAY = 5
SAFE_PROMOTE_DELAY = 4
SAFE_DEMOTE_DELAY = 4

# ═══════════════════════════════════════════════════════
#   STATE
# ═══════════════════════════════════════════════════════
active_raids = {"users": {}, "stats": {}, "start_time": {}, "raid_type": {}}
admin_only_chats = {}
pm_delete_enabled = False
afk_users = {}
afk_stats = {}
bots_state = {"bots_list": []}
START_TIME = datetime.now()

sudo_users: Set[int] = set()
ext_admins: Set[int] = set()
ext_notes: Dict[int, str] = {}
ext_spam_texts: list = []
spray_tasks: Dict[int, asyncio.Task] = {}
SPRAY_DELAY = 0.5
watch_spam: Dict[tuple, Dict] = {}
antidel_enabled = False
antidel_cache: Dict[int, Dict] = {}
ext_global_muted: Set[int] = set()
auto_react_emoji = None
FASTGC_STATE = {"active": False, "template": None, "task": None, "chat_id": None}
GC_FAST_INTERVAL = 1
replygod_users: Set[int] = set()
replyarya_users: Dict[int, Dict] = {}
rall_chats: Set[int] = set()
raidall_chats: Dict[int, str] = {}
hosted_scripts: Dict[int, Dict[str, Any]] = {}
hosted_menus: Dict[int, Dict[str, Dict[str, Any]]] = {}

aryaspecial_pending:  Dict[tuple, Dict] = {}
aryaspecial_sessions: Dict[tuple, "UserhostSession"] = {}
ARYASPECIAL_PENDING_TTL = 600

GC_FAST_EMOJIS = ["❤️","🧡","💛","💚","💙","💜","🖤","🤍","🤎","🩷","🩵","🩶",
                  "💖","💘","💝","💗","💓","💞","💕","💟","❣️","❤️‍🔥","❤️‍🩹"]

reply_texts = [
    "⋆｡ﾟ☁︎｡𝐂ʏᴜ 𝐑ᴇ मदरचोद 𝐒ᴜᴋᴜɴᴀ बाप के सामने 𝐅ʏᴛᴇʀ 𝐁ᴀɴᴇɢᴀ ⋆𓂃 ོ☼𓂃 😂🔥",
    "नहीं नहीं तेरी मां को 𝐒ɪʀғ 𝐒ᴜᴋᴜɴᴀ बाप चोद सकता है 👑 sᴀᴍᴊʜᴀ ʀᴀɴᴅɪᴋᴇ ???",
    "तेरी मां का 𝐒ᴛʏʟɪsʜ भोसड़ा 😱",
    "𝑻𝒆𝒓𝒚 𝒎𝒂𝒂 𝒓𝒂𝒏𝒅𝒂𝒍 𝒉 𝒃𝒂𝒔 𝒃𝒂𝒂𝒕 𝒌𝒉𝒂𝒕𝒂𝒎 😡🔥",
]

# ═══════════════════════════════════════════════════════
#   PERMISSIONS
# ═══════════════════════════════════════════════════════
def is_owner(uid: int) -> bool:
    return uid == OWNER_ID or uid == ARYA_BOT_OWNER

def is_authorized(uid: int) -> bool:
    return is_owner(uid) or uid in sudo_users or uid in ext_admins

def load_sudo_users():
    global sudo_users
    try:
        if SUDO_USERS_FILE.exists():
            with open(SUDO_USERS_FILE, "r") as f:
                sudo_users = set(int(x) for x in json.load(f))
    except: pass

def save_sudo_users():
    try:
        with open(SUDO_USERS_FILE, "w") as f: json.dump(sorted(sudo_users), f)
    except: pass

# ═══════════════════════════════════════════════════════
#   DATA LOADERS
# ═══════════════════════════════════════════════════════
def load_bot_list():
    global bots_state
    try:
        if BOT_LIST_FILE.exists():
            with open(BOT_LIST_FILE, 'r') as f:
                stored = json.load(f).get("bots_list", [])
                if stored: bots_state["bots_list"] = stored; return
    except: pass
    bots_state["bots_list"] = [b.lstrip('@') for b in BOTS]
    save_bot_list()

def save_bot_list():
    try:
        with open(BOT_LIST_FILE, 'w') as f:
            json.dump({"bots_list": bots_state["bots_list"]}, f)
    except: pass

def load_ext_state():
    global ext_admins, ext_notes, ext_spam_texts
    try:
        if ADMINS_EXT_FILE.exists():
            with open(ADMINS_EXT_FILE, "r") as f: ext_admins = set(int(x) for x in json.load(f))
        if NOTES_EXT_FILE.exists():
            with open(NOTES_EXT_FILE, "r") as f: ext_notes = {int(k): str(v) for k, v in json.load(f).items()}
        if SPAM_TEXTS_EXT_FILE.exists():
            with open(SPAM_TEXTS_EXT_FILE, "r") as f: ext_spam_texts = [str(x) for x in json.load(f)]
    except: pass

def save_ext_admins():
    try:
        with open(ADMINS_EXT_FILE, "w") as f: json.dump(sorted(ext_admins), f)
    except: pass

def save_ext_notes():
    try:
        with open(NOTES_EXT_FILE, "w") as f: json.dump(ext_notes, f, ensure_ascii=False)
    except: pass

def save_ext_spam_texts():
    try:
        with open(SPAM_TEXTS_EXT_FILE, "w") as f: json.dump(ext_spam_texts, f, ensure_ascii=False)
    except: pass

# ═══════════════════════════════════════════════════════
#   PM ASSISTANT
# ═══════════════════════════════════════════════════════
class PersonalAssistant:
    def __init__(self):
        self.data = {
            "config": {"alive_name": DEFAULTUSER, "assistant_name": DEFAULTUSER + " USERBOT",
                       "pmpermit_pic": DEFAULT_PMPERMIT_PIC, "use_pic": True, "max_warnings": 5},
            "users": {}, "warnings": {}, "approved_users": [], "user_states": {},
        }
        self._load()

    def _load(self):
        try:
            if not ASSISTANT_DB_FILE.exists(): return
            with open(ASSISTANT_DB_FILE, "r") as f: saved = json.load(f)
            if isinstance(saved.get("config"), dict):
                self.data["config"].update(saved["config"])
            for k in ("users", "warnings", "user_states"):
                if isinstance(saved.get(k), dict):
                    self.data[k].update(saved[k])
            if isinstance(saved.get("approved_users"), list):
                self.data["approved_users"] = saved["approved_users"]
        except Exception as e:
            logging.debug(f"assistant._load: {e}")

    def _save(self):
        try:
            with open(ASSISTANT_DB_FILE, "w") as f: json.dump(self.data, f, indent=2)
        except: pass

    async def send_message(self, event, mtype, **kwargs):
        try: target = await event.get_sender()
        except: target = event.chat_id
        cfg = self.data["config"]
        texts = {
            "introduction": [f"👋 Hi! I'm {cfg['assistant_name']}.\nType 'ok' to continue."],
            "acknowledgment": [f"👍 Thanks! I'll notify {cfg['alive_name']}."],
            "warning": ["⚠️ Warning {warn_count}/{max_warnings}"],
            "approved": ["✅ You are now approved!"],
            "disapproved": ["❌ Your approval has been revoked."],
            "blocked": ["🚫 You have been blocked."],
        }
        msg = random.choice(texts.get(mtype, [])).format(**kwargs)
        if mtype == "introduction" and cfg.get("use_pic"):
            try: await event.client.send_file(target, cfg["pmpermit_pic"], caption=msg)
            except: await event.reply(msg)
        else: await event.reply(msg)

    async def handle_message(self, event):
        if not event.is_private: return
        sender = await event.get_sender()
        uid = str(sender.id)
        if sender.bot or uid in self.data["approved_users"]: return
        text = (event.message.text or "").lower()
        if uid not in self.data["users"]:
            self.data["users"][uid] = {"name": sender.first_name, "first_seen": datetime.now().isoformat()}
            self.data["user_states"][uid] = "introduced"
            self.data["warnings"][uid] = 0
            await self.send_message(event, "introduction"); self._save(); return
        if self.data["user_states"].get(uid) == "introduced" and text in ("ok", "okay"):
            self.data["user_states"][uid] = "acknowledged"
            await self.send_message(event, "acknowledgment"); self._save(); return
        self.data["warnings"][uid] = self.data["warnings"].get(uid, 0) + 1
        if self.data["warnings"][uid] >= self.data["config"]["max_warnings"]:
            await self.send_message(event, "blocked")
            await event.client(BlockRequest(int(uid)))
            self._save(); return
        await self.send_message(event, "warning", warn_count=self.data["warnings"][uid],
                                max_warnings=self.data["config"]["max_warnings"])
        self._save()

assistant = PersonalAssistant()

# ═══════════════════════════════════════════════════════
#   HELPERS
# ═══════════════════════════════════════════════════════
def readable_time(s):
    if s < 60: return f"{s}s"
    elif s < 3600: return f"{s//60}m {s%60}s"
    elif s < 86400: return f"{s//3600}h {(s%3600)//60}m"
    else: return f"{s//86400}d {(s%86400)//3600}h"

def _cleanup_later(path: str, delay: int = 60):
    async def _do():
        await asyncio.sleep(delay)
        try: os.remove(path)
        except: pass
    try: asyncio.create_task(_do())
    except: pass

_admin_cache: Dict[tuple, tuple] = {}
ADMIN_CACHE_TTL = 60

def _invalidate_admin_cache(chat_id=None, user_id=None):
    if chat_id is None: _admin_cache.clear()
    elif user_id is None:
        for k in [k for k in _admin_cache if k[0] == chat_id]: _admin_cache.pop(k, None)
    else: _admin_cache.pop((chat_id, user_id), None)

async def is_user_admin(client, chat_id, user_id):
    key = (chat_id, user_id); now = time.time()
    cached = _admin_cache.get(key)
    if cached and (now - cached[1]) < ADMIN_CACHE_TTL: return cached[0]
    try:
        result = False
        async for admin in client.iter_participants(chat_id, filter=ChannelParticipantsAdmins):
            if admin.id == user_id: result = True; break
        _admin_cache[key] = (result, now); return result
    except: return False

def load_admin_only():
    global admin_only_chats
    try:
        if ADMIN_ONLY_FILE.exists():
            with open(ADMIN_ONLY_FILE, 'r') as f: admin_only_chats = {int(k): v for k, v in json.load(f).items()}
    except: pass

def save_admin_only():
    try:
        with open(ADMIN_ONLY_FILE, 'w') as f: json.dump({str(k): v for k, v in admin_only_chats.items()}, f)
    except: pass

def load_pm_delete():
    global pm_delete_enabled
    try:
        if PM_DELETE_FILE.exists():
            with open(PM_DELETE_FILE, 'r') as f: pm_delete_enabled = json.load(f).get("enabled", False)
    except: pass

def save_pm_delete():
    try:
        with open(PM_DELETE_FILE, 'w') as f: json.dump({"enabled": pm_delete_enabled}, f)
    except: pass

# ═══════════════════════════════════════════════════════
#   BOT STATE
# ═══════════════════════════════════════════════════════
class BotState:
    def __init__(self):
        self.safe_users: Set[int] = set()
        self.safe_usernames: Dict[str, int] = {}
        self.auto_delete_chats: Dict[int, bool] = {}
        self.delete_target_users: Dict[int, Set[int]] = {}
        self.delete_target_usernames: Dict[int, Set[str]] = {}
        self.original_name: str = None
        self.original_photo: any = None
        self.load_data()

    def load_data(self):
        try:
            if SAFE_USERS_FILE.exists():
                with open(SAFE_USERS_FILE, "r") as f:
                    data = json.load(f)
                    if isinstance(data, dict):
                        self.safe_users = set(data.get("user_ids", []))
                        self.safe_usernames = data.get("usernames", {})
                    else: self.safe_users = set(data)
        except: pass
        try:
            if AUTO_DELETE_FILE.exists():
                with open(AUTO_DELETE_FILE, "r") as f:
                    self.auto_delete_chats = {int(k): v for k, v in json.load(f).items()}
        except: pass
        try:
            if DELETE_USERS_FILE.exists():
                with open(DELETE_USERS_FILE, "r") as f:
                    data = json.load(f)
                    self.delete_target_users = {int(k): set(v.get("user_ids", [])) for k, v in data.items()}
                    self.delete_target_usernames = {int(k): set(v.get("usernames", [])) for k, v in data.items()}
        except: pass
        try:
            if AFK_USERS_FILE.exists():
                with open(AFK_USERS_FILE, 'r') as f:
                    for uid, d in json.load(f).items(): afk_users[int(uid)] = d
        except: pass
        try:
            if AFK_STATS_FILE.exists():
                with open(AFK_STATS_FILE, 'r') as f:
                    afk_stats.update({int(k): v for k, v in json.load(f).items()})
        except: pass
        load_admin_only(); load_pm_delete()

    def save_safe_users(self):
        try:
            with open(SAFE_USERS_FILE, "w") as f:
                json.dump({"user_ids": list(self.safe_users), "usernames": self.safe_usernames}, f)
        except: pass

    def save_auto_delete(self):
        try:
            with open(AUTO_DELETE_FILE, "w") as f: json.dump(self.auto_delete_chats, f)
        except: pass

    def save_delete_targets(self):
        try:
            data = {str(cid): {"user_ids": list(self.delete_target_users.get(cid, set())),
                              "usernames": list(self.delete_target_usernames.get(cid, set()))}
                    for cid in self.delete_target_users}
            with open(DELETE_USERS_FILE, "w") as f: json.dump(data, f)
        except: pass

    def add_safe_user(self, user_id, username=None):
        self.safe_users.add(user_id)
        if username: self.safe_usernames[username.lower()] = user_id
        self.save_safe_users()

    def is_user_safe(self, user_id, username=None):
        if user_id in self.safe_users: return True
        if username and username.lower() in self.safe_usernames: return True
        return False

    def add_delete_target(self, chat_id, user_id, username=None):
        self.delete_target_users.setdefault(chat_id, set()).add(user_id)
        self.delete_target_usernames.setdefault(chat_id, set())
        if username: self.delete_target_usernames[chat_id].add(username.lower())
        self.save_delete_targets()

    def should_delete_user(self, chat_id, user_id, username=None):
        if chat_id not in self.delete_target_users: return False
        if user_id in self.delete_target_users[chat_id]: return True
        if username and chat_id in self.delete_target_usernames:
            return username.lower() in self.delete_target_usernames[chat_id]
        return False

state = BotState()

# ═══════════════════════════════════════════════════════
#   CLIENT
# ═══════════════════════════════════════════════════════
client = TelegramClient('Arya', API_ID, API_HASH)

load_bot_list()
load_ext_state()
load_sudo_users()

# ═══════════════════════════════════════════════════════
#   PERMISSION GATE
# ═══════════════════════════════════════════════════════
@client.on(events.NewMessage(pattern=r'^\.'))
async def permission_gate(event):
    if event.out: return
    if is_authorized(event.sender_id): return
    try: await event.reply(DENY_MSG)
    except: pass
    raise events.StopPropagation

# ═══════════════════════════════════════════════════════
#   SUDO COMMANDS
# ═══════════════════════════════════════════════════════
@client.on(events.NewMessage(pattern=r'^\.sudo$'))
async def sudo_add_cmd(event):
    if not is_owner(event.sender_id): return await event.reply("❌ Only OWNER!")
    if not event.is_reply: return await event.reply("❌ Reply to a user with `.sudo`")
    r = await event.get_reply_message(); uid = r.sender_id
    if is_owner(uid): return await event.reply("⚠️ Already owner")
    if uid in sudo_users: return await event.reply(f"⚠️ Already sudo: `{uid}`")
    sudo_users.add(uid); save_sudo_users()
    try: u = await client.get_entity(uid); nm = getattr(u, 'first_name', str(uid))
    except: nm = str(uid)
    await event.reply(f"✅ **Sudo added!**\n👤 {nm}\n🆔 `{uid}`")

@client.on(events.NewMessage(pattern=r'^\.sudolist$'))
async def sudo_list_cmd(event):
    if not is_owner(event.sender_id): return await event.reply("❌ Only OWNER!")
    if not sudo_users: return await event.reply("📭 **No sudo users**")
    lines = [f"👑 **SUDO USERS ({len(sudo_users)})**\n"]
    for uid in sorted(sudo_users):
        try:
            u = await client.get_entity(uid)
            nm = getattr(u, 'first_name', str(uid))
            un = getattr(u, 'username', '')
            lines.append(f"• {nm}" + (f" (@{un})" if un else "") + f" — `{uid}`")
        except: lines.append(f"• `{uid}`")
    await event.reply("\n".join(lines))

@client.on(events.NewMessage(pattern=r'^\.remsudo$'))
async def sudo_remove_one_cmd(event):
    if not is_owner(event.sender_id): return await event.reply("❌ Only OWNER!")
    if not event.is_reply: return await event.reply("❌ Reply to a user with `.remsudo`")
    r = await event.get_reply_message(); uid = r.sender_id
    if uid not in sudo_users: return await event.reply(f"⚠️ Not a sudo user")
    sudo_users.discard(uid); save_sudo_users()
    await event.reply(f"✅ **Sudo removed:** `{uid}`")

@client.on(events.NewMessage(pattern=r'^\.removesudoall$'))
async def sudo_remove_all_cmd(event):
    if not is_owner(event.sender_id): return await event.reply("❌ Only OWNER!")
    count = len(sudo_users); sudo_users.clear(); save_sudo_users()
    await event.reply(f"✅ **All sudo removed!** ({count} users)\n🔒 Only OWNER can use commands now")

# ═══════════════════════════════════════════════════════
#   ⚡ BLINKING MENU SYSTEM v3 (0.5s, .menu + .menu1-8) ⚡
# ═══════════════════════════════════════════════════════
MENU_BLINK_INTERVAL = 0.5
COLOR_WHEEL = ["🔴", "🟠", "🟡", "🟢", "🔵", "🟣"]

def _color_strip(offset, length):
    return "".join(COLOR_WHEEL[(offset + i) % 6] for i in range(length))

def _themed_strip(emojis, offset):
    n = len(emojis)
    return "".join(emojis[(offset + i) % n] for i in range(n))

def _themed_strip_rev(emojis, offset):
    n = len(emojis)
    return "".join(emojis[(offset + n - 1 - i) % n] for i in range(n))

MENU_DATA = {
    "menu": {
        "type": "main",
        "groups": [
            [
                (".menu",  "𝙱𝚄𝚃𝚃𝙾𝙽𝚂 𝙼𝙴𝙽𝚄"),
                (".menu1", "𝙰𝙳𝙼𝙸𝙽"),
                (".menu2", "𝚁𝙰𝙸𝙳"),
                (".menu3", "𝚂𝙿𝙰𝙼"),
                (".menu4", "𝙿𝚁𝙾𝚃𝙴𝙲𝚃𝙸𝙾𝙽"),
                (".menu5", "𝚃𝙾𝙾𝙻𝚂"),
                (".menu6", "𝙷𝙾𝚂𝚃"),
                (".menu7", "𝙼𝙴𝙳𝙸𝙰"),
                (".menu8", "𝙵𝚄𝙽"),
            ]
        ],
    },
    "menu1": {
        "type": "color", "start": 3,
        "icon": "👑", "title": "𝐀𝐃𝐌𝐈𝐍",
        "groups": [
            [(".ban","𝙱𝙰𝙽 𝚄𝚂𝙴𝚁"), (".unban","𝚄𝙽𝙱𝙰𝙽 𝚄𝚂𝙴𝚁"), (".kick","𝙺𝙸𝙲𝙺 𝚄𝚂𝙴𝚁"),
             (".throw","𝚃𝙷𝚁𝙾𝚆 𝚄𝚂𝙴𝚁"), (".promote","𝙿𝚁𝙾𝙼𝙾𝚃𝙴 𝚁𝙾𝙻𝙴"), (".demote","𝙳𝙴𝙼𝙾𝚃𝙴 𝚁𝙾𝙻𝙴")],
            [(".pin","𝙿𝙸𝙽 𝙼𝚂𝙶"), (".unpin","𝚄𝙽𝙿𝙸𝙽 𝙼𝚂𝙶"),
             (".pinall","𝙿𝙸𝙽 𝙰𝙻𝙻 𝙼𝚂𝙶𝚂"), (".unpinall","𝚄𝙽𝙿𝙸𝙽 𝙰𝙻𝙻 𝙼𝚂𝙶𝚂"),
             (".slowmode","𝚂𝙻𝙾𝚆𝙼𝙾𝙳𝙴 𝙾𝙽/𝙾𝙵𝙵"), (".purge","𝙿𝚄𝚁𝙶𝙴 𝙼𝚂𝙶𝚂")],
            [(".lock","𝙻𝙾𝙲𝙺 𝙲𝙷𝙰𝚃"), (".unlock","𝚄𝙽𝙻𝙾𝙲𝙺 𝙲𝙷𝙰𝚃")],
            [(".listbots","𝙻𝙸𝚂𝚃 𝙱𝙾𝚃𝚂"), (".addlist","𝙰𝙳𝙳 𝙱𝙾𝚃 𝙻𝙸𝚂𝚃"),
             (".delbot","𝙳𝙴𝙻𝙴𝚃𝙴 𝙱𝙾𝚃"), (".addbots","𝙰𝙳𝙳 𝙼𝚄𝙻𝚃𝙸 𝙱𝙾𝚃𝚂"),
             (".giveadmin","𝙶𝙸𝚅𝙴 𝙰𝙳𝙼𝙸𝙽"), (".takeadmin","𝚃𝙰𝙺𝙴 𝙰𝙳𝙼𝙸𝙽"),
             (".creategc","𝙲𝚁𝙴𝙰𝚃𝙴 𝙶𝚁𝙾𝚄𝙿")],
            [(".sudo","𝙰𝙳𝙳 𝚂𝚄𝙳𝙾"), (".sudolist","𝚂𝚄𝙳𝙾 𝙻𝙸𝚂𝚃"),
             (".remsudo","𝚁𝙴𝙼𝙾𝚅𝙴 𝚂𝚄𝙳𝙾"), (".removesudoall","𝙲𝙻𝙴𝙰𝚁 𝙰𝙻𝙻 𝚂𝚄𝙳𝙾")],
            [(".safe","𝙰𝙳𝙳 𝚂𝙰𝙵𝙴 𝚄𝚂𝙴𝚁"), (".unsafe","𝚁𝙴𝙼𝙾𝚅𝙴 𝚂𝙰𝙵𝙴"),
             (".safelist","𝚂𝙰𝙵𝙴 𝙻𝙸𝚂𝚃"), (".clearsafe","𝙲𝙻𝙴𝙰𝚁 𝚂𝙰𝙵𝙴")],
            [(".admins","𝙰𝙳𝙼𝙸𝙽𝚂 𝙻𝙸𝚂𝚃"), (".addadmin","𝙰𝙳𝙳 𝙰𝙳𝙼𝙸𝙽"),
             (".deladmin","𝙳𝙴𝙻 𝙰𝙳𝙼𝙸𝙽")],
            [(".folder","𝙱𝙾𝚃 𝙵𝙾𝙻𝙳𝙴𝚁")],
            [(".approve","𝙰𝙿𝙿𝚁𝙾𝚅𝙴 𝚄𝚂𝙴𝚁"), (".disapprove","𝙳𝙸𝚂𝙰𝙿𝙿𝚁𝙾𝚅𝙴 𝚄𝚂𝙴𝚁"),
             (".listapproved","𝙰𝙿𝙿𝚁𝙾𝚅𝙴𝙳 𝙻𝙸𝚂𝚃"), (".setpermitpic","𝚂𝙴𝚃 𝙿𝙴𝚁𝙼𝙸𝚃 𝙿𝙸𝙲"),
             (".togglepermitpic","𝚃𝙾𝙶𝙶𝙻𝙴 𝙿𝙴𝚁𝙼𝙸𝚃"), (".block","𝙱𝙻𝙾𝙲𝙺 𝚄𝚂𝙴𝚁")],
        ],
    },
    "menu2": {
        "type": "color", "start": 0,
        "icon": "⚔️", "title": "𝐑𝐀𝐈𝐃",
        "groups": [
            [(".replygod","𝚁𝙴𝙿𝙻𝚈 𝙶𝙾𝙳 𝙱𝙻𝙰𝚂𝚃"), (".sgod","𝚂𝚃𝙾𝙿 𝙶𝙾𝙳"),
             (".replyarya","𝚁𝙴𝙿𝙻𝚈 𝙰𝚁𝚈𝙰 𝙱𝙻𝙰𝚂𝚃"), (".smarya","𝚂𝚃𝙾𝙿 𝙰𝚁𝚈𝙰")],
            [(".replyraid","𝚁𝙴𝙿𝙻𝚈 𝚁𝙰𝙸𝙳"), (".dreplyraid","𝙳𝙴𝙻 𝚁𝙴𝙿𝙻𝚈 𝚁𝙰𝙸𝙳"),
             (".stopraid","𝚂𝚃𝙾𝙿 𝚁𝙰𝙸𝙳"), (".raidinfo","𝚁𝙰𝙸𝙳 𝙸𝙽𝙵𝙾")],
            [(".rall","𝚁𝙰𝙸𝙳 𝙰𝙻𝙻"), (".srall","𝚂𝚃𝙾𝙿 𝚁𝙰𝙸𝙳 𝙰𝙻𝙻"),
             (".raidall","𝚁𝙰𝙸𝙳 𝙰𝙻𝙻 𝚃𝙴𝚇𝚃"), (".sraidall","𝚂𝚃𝙾𝙿 𝚁𝙰𝙸𝙳 𝙰𝙻𝙻"),
             (".raidslist","𝚁𝙰𝙸𝙳𝚂 𝙻𝙸𝚂𝚃")],
        ],
    },
    "menu3": {
        "type": "themed", "emojis": ["💣","💥","🔥","☄️"],
        "icon": "💣", "title": "𝐒𝐏𝐀𝐌",
        "groups": [
            [(".spray","𝚂𝙿𝚁𝙰𝚈 𝙰𝚃𝚃𝙰𝙲𝙺"), (".dspray","𝙳𝙴𝙻 𝚂𝙿𝚁𝙰𝚈"),
             (".tspray","𝚃𝙸𝙼𝙴 𝚂𝙿𝚁𝙰𝚈"), (".rspray","𝚁𝙰𝙽𝙳𝙾𝙼 𝚂𝙿𝚁𝙰𝚈"),
             (".multispray","𝙼𝚄𝙻𝚃𝙸 𝚂𝙿𝚁𝙰𝚈")],
            [(".countspray","𝙲𝙾𝚄𝙽𝚃 𝚂𝙿𝚁𝙰𝚈"), (".spraydelay","𝚂𝙿𝚁𝙰𝚈 𝙳𝙴𝙻𝙰𝚈")],
            [(".addtext","𝙰𝙳𝙳 𝚃𝙴𝚇𝚃"), (".listtexts","𝙻𝙸𝚂𝚃 𝚃𝙴𝚇𝚃𝚂"),
             (".edittext","𝙴𝙳𝙸𝚃 𝚃𝙴𝚇𝚃"), (".deltext","𝙳𝙴𝙻 𝚃𝙴𝚇𝚃"),
             (".cleartext","𝙲𝙻𝙴𝙰𝚁 𝙰𝙻𝙻")],
        ],
    },
    "menu4": {
        "type": "color", "start": 1,
        "icon": "💢", "title": "𝐏𝐑𝐎𝐓𝐄𝐂𝐓𝐈𝐎𝐍",
        "groups": [
            [(".antidel","𝙰𝙽𝚃𝙸 𝙳𝙴𝙻𝙴𝚃𝙴 𝙼𝚂𝙶"), (".watchspam","𝚆𝙰𝚃𝙲𝙷 𝚂𝙿𝙰𝙼 𝙲𝙷𝙰𝚃"),
             (".unwatchspam","𝚄𝙽𝚆𝙰𝚃𝙲𝙷 𝚂𝙿𝙰𝙼"), (".watchlist","𝚆𝙰𝚃𝙲𝙷 𝙻𝙸𝚂𝚃")],
            [(".mute","𝙼𝚄𝚃𝙴 𝚄𝚂𝙴𝚁"), (".unmute","𝚄𝙽𝙼𝚄𝚃𝙴 𝚄𝚂𝙴𝚁"),
             (".muteall","𝙼𝚄𝚃𝙴 𝙰𝙻𝙻"), (".unmuteall","𝚄𝙽𝙼𝚄𝚃𝙴 𝙰𝙻𝙻")],
            [(".gmute","𝙶𝙻𝙾𝙱𝙰𝙻 𝙼𝚄𝚃𝙴"), (".gunmute","𝙶𝙻𝙾𝙱𝙰𝙻 𝚄𝙽𝙼𝚄𝚃𝙴"),
             (".mutelist","𝙼𝚄𝚃𝙴𝙳 𝚄𝚂𝙴𝚁𝚂 𝙻𝙸𝚂𝚃")],
            [(".adminonly","𝙰𝙳𝙼𝙸𝙽 𝙾𝙽𝙻𝚈 𝙼𝙾𝙳𝙴"), (".adminoff","𝙰𝙳𝙼𝙸𝙽 𝙼𝙾𝙳𝙴 𝙾𝙵𝙵")],
            [(".pmdel","𝙿𝙼 𝙳𝙴𝙻𝙴𝚃𝙴 𝙾𝙽"), (".pmdeloff","𝙿𝙼 𝙳𝙴𝙻𝙴𝚃𝙴 𝙾𝙵𝙵")],
            [(".ar","𝙰𝚄𝚃𝙾 𝚁𝙴𝙰𝙲𝚃"), (".sar","𝚂𝚃𝙾𝙿 𝙰𝚄𝚃𝙾 𝚁𝙴𝙰𝙲𝚃"),
             (".fastgc","𝙵𝙰𝚂𝚃 𝙶𝙲 𝚃𝙸𝚃𝙻𝙴")],
        ],
    },
    "menu5": {
        "type": "themed", "emojis": ["⚙️","🛠️","💎","🔮"],
        "icon": "🛠️", "title": "𝐓𝐎𝐎𝐋𝐒",
        "groups": [
            [(".yt","𝚈𝙾𝚄𝚃𝚄𝙱𝙴 𝚂𝙴𝙰𝚁𝙲𝙷"), (".song","𝙳𝙾𝚆𝙽𝙻𝙾𝙰𝙳 𝚂𝙾𝙽𝙶"),
             (".music","𝙿𝙻𝙰𝚈 𝙼𝚄𝚂𝙸𝙲"), (".logo","𝙲𝚁𝙴𝙰𝚃𝙴 𝙻𝙾𝙶𝙾"),
             (".fem","𝙵𝙰𝙼𝙾𝚄𝚂 𝙻𝙾𝙶𝙾"), (".custmstk","𝙲𝚄𝚂𝚃𝙾𝙼 𝚂𝚃𝙸𝙲𝙺𝙴𝚁"),
             (".cs","𝚂𝙷𝙾𝚁𝚃 𝙲𝚄𝚃 𝚂𝚃𝙺")],
            [(".cat","𝙲𝙰𝚃 𝙸𝙼𝙰𝙶𝙴"), (".dog","𝙳𝙾𝙶 𝙸𝙼𝙰𝙶𝙴"),
             (".wasted","𝚆𝙰𝚂𝚃𝙴𝙳 𝙴𝙵𝙵𝙴𝙲𝚃")],
            [(".tts","𝚃𝙴𝚇𝚃 𝚃𝙾 𝚂𝙿𝙴𝙴𝙲𝙷"), (".qrcode","𝚀𝚁 𝙶𝙴𝙽𝙴𝚁𝙰𝚃𝙾𝚁"),
             (".calc","𝙲𝙰𝙻𝙲𝚄𝙻𝙰𝚃𝙾𝚁"), (".weather","𝚆𝙴𝙰𝚃𝙷𝙴𝚁 𝙸𝙽𝙵𝙾"),
             (".ip","𝙸𝙿 𝚃𝚁𝙰𝙲𝙺𝙴𝚁"), (".short","𝚄𝚁𝙻 𝚂𝙷𝙾𝚁𝚃𝙴𝙽𝙴𝚁"),
             (".google","𝙶𝙾𝙾𝙶𝙻𝙴 𝚂𝙴𝙰𝚁𝙲𝙷")],
            [(".fancy","𝙵𝙰𝙽𝙲𝚈 𝚃𝙴𝚇𝚃"), (".style","𝚂𝚃𝚈𝙻𝙴 𝙵𝙾𝙽𝚃𝚂"),
             (".emoji","𝙴𝙼𝙾𝙹𝙸 𝙼𝙸𝚇")],
            [(".id","𝙶𝙴𝚃 𝙲𝙷𝙰𝚃 𝙸𝙳"), (".dc","𝙳𝙸𝚂𝙲𝙾𝚁𝙳 𝙻𝙸𝙽𝙺"),
             (".info","𝚄𝚂𝙴𝚁 𝙸𝙽𝙵𝙾"), (".ping","𝙱𝙾𝚃 𝚂𝙿𝙴𝙴𝙳"),
             (".uptime","𝚁𝚄𝙽𝙽𝙸𝙽𝙶 𝚃𝙸𝙼𝙴")],
            [(".notesadd","𝙰𝙳𝙳 𝙽𝙾𝚃𝙴"), (".noteslist","𝙽𝙾𝚃𝙴𝚂 𝙻𝙸𝚂𝚃"),
             (".notesdelete","𝙳𝙴𝙻𝙴𝚃𝙴 𝙽𝙾𝚃𝙴")],
            [(".copy","𝙲𝙾𝙿𝚈 𝙿𝚁𝙾𝙵𝙸𝙻𝙴"), (".normal","𝚁𝙴𝚂𝚃𝙾𝚁𝙴 𝙿𝚁𝙾𝙵𝙸𝙻𝙴"),
             (".afk","𝙰𝙵𝙺 𝙾𝙽"), (".unafk","𝙰𝙵𝙺 𝙾𝙵𝙵"),
             (".afkstats","𝙰𝙵𝙺 𝚂𝚃𝙰𝚃𝚄𝚂"), (".afkquote","𝙰𝙵𝙺 𝚀𝚄𝙾𝚃𝙴")],
        ],
    },
    "menu6": {
        "type": "themed", "emojis": ["🛰️","🚀","🛸","🌌"],
        "icon": "🚀", "title": "𝐇𝐎𝐒𝐓",
        "groups": [
            [(".aryahost","𝚂𝚃𝙰𝚁𝚃 𝙰𝚁𝚈𝙰 𝙷𝙾𝚂𝚃"), (".mentalhost","𝚂𝚃𝙰𝚁𝚃 𝙼𝙴𝙽𝚃𝙰𝙻 𝙷𝙾𝚂𝚃"),
             (".stoparyahost","𝚂𝚃𝙾𝙿 𝙰𝚁𝚈𝙰 𝙷𝙾𝚂𝚃"), (".stopmentalhost","𝚂𝚃𝙾𝙿 𝙼𝙴𝙽𝚃𝙰𝙻 𝙷𝙾𝚂𝚃"),
             (".stophost","𝚂𝚃𝙾𝙿 𝙰𝙻𝙻 𝙷𝙾𝚂𝚃𝚂")],
            [(".hoststat","𝙷𝙾𝚂𝚃 𝚂𝚃𝙰𝚃𝚄𝚂"), (".hostlog","𝙷𝙾𝚂𝚃 𝙻𝙾𝙶𝚂"),
             (".menufile1","𝙼𝙴𝙽𝚄 𝙵𝙸𝙻𝙴 𝟷"), (".menufile2","𝙼𝙴𝙽𝚄 𝙵𝙸𝙻𝙴 𝟸"),
             (".globalstophost","𝙶𝙻𝙾𝙱𝙰𝙻 𝚂𝚃𝙾𝙿")],
            [(".userhost","𝚄𝚂𝙴𝚁 𝙷𝙾𝚂𝚃 𝟷"), (".userhost 2","𝚄𝚂𝙴𝚁 𝙷𝙾𝚂𝚃 𝟸"),
             (".stopuser","𝚂𝚃𝙾𝙿 𝚄𝚂𝙴𝚁 𝙷𝙾𝚂𝚃"), (".userhoststat","𝚄𝚂𝙴𝚁 𝙷𝙾𝚂𝚃 𝚂𝚃𝙰𝚃"),
             (".userhostlog","𝚄𝚂𝙴𝚁 𝙷𝙾𝚂𝚃 𝙻𝙾𝙶")],
            [(".Aryaspecialhost","𝙰𝚁𝚈𝙰 𝚂𝙿𝙴𝙲𝙸𝙰𝙻 𝙷𝙾𝚂𝚃"),
             (".stopAryaspecialhost","𝚂𝚃𝙾𝙿 𝚂𝙿𝙴𝙲𝙸𝙰𝙻"),
             (".folder","𝙷𝙾𝚂𝚃 𝙵𝙾𝙻𝙳𝙴𝚁")],
        ],
    },
    "menu7": {
        "type": "themed", "emojis": ["🎨","🎬","🎞️","🔮"],
        "icon": "🎨", "title": "𝐌𝐄𝐃𝐈𝐀",
        "groups": [
            [(".yt","𝚈𝙾𝚄𝚃𝚄𝙱𝙴 𝟽𝟸𝟶𝚙"), (".song","𝙰𝚄𝙳𝙸𝙾 𝙼𝟺𝙰"),
             (".music","𝙻𝙴𝙶𝙰𝙲𝚈 𝙰𝚄𝙳𝙸𝙾"), (".logo","𝚁𝙰𝙽𝙳𝙾𝙼 𝙳𝙿 𝙻𝙾𝙶𝙾"),
             (".fem","𝙵𝙰𝙼𝙾𝚄𝚂 𝙻𝙾𝙶𝙾"), (".custmstk","𝙲𝚄𝚂𝚃𝙾𝙼 𝚂𝚃𝙸𝙲𝙺𝙴𝚁"),
             (".cs","𝚂𝙷𝙾𝚁𝚃 𝙲𝚄𝚃 𝚂𝚃𝙺")],
            [(".cat","𝚁𝙰𝙽𝙳𝙾𝙼 𝙲𝙰𝚃"), (".dog","𝚁𝙰𝙽𝙳𝙾𝙼 𝙳𝙾𝙶"),
             (".wasted","𝚆𝙰𝚂𝚃𝙴𝙳 𝙴𝙵𝙵𝙴𝙲𝚃")],
            [(".tts","𝚃𝙴𝚇𝚃 𝚃𝙾 𝚂𝙿𝙴𝙴𝙲𝙷"), (".qrcode","𝚀𝚁 𝙲𝙾𝙳𝙴")],
        ],
    },
    "menu8": {
        "type": "themed", "emojis": ["💋","🍭","🎀","💖"],
        "icon": "💋", "title": "𝐅𝐔𝐍",
        "groups": [
            [(".roast","𝚁𝙾𝙰𝚂𝚃 𝚄𝚂𝙴𝚁"), (".shayari","𝚂𝙷𝙰𝚈𝙰𝚁𝙸 𝙶𝙴𝙽"),
             (".joke","𝚁𝙰𝙽𝙳𝙾𝙼 𝙹𝙾𝙺𝙴"), (".quote","𝙼𝙾𝚃𝙸𝚅𝙰𝚃𝙸𝙾𝙽𝙰𝙻"),
             (".qt","𝚀𝚄𝙸𝙲𝙺 𝚃𝙴𝚇𝚃 𝙵𝚄𝙽")],
            [(".truth","𝚃𝚁𝚄𝚃𝙷 𝚀𝚄𝙴𝚂𝚃𝙸𝙾𝙽"), (".dare","𝙳𝙰𝚁𝙴 𝙲𝙷𝙰𝙻𝙻𝙴𝙽𝙶𝙴"),
             (".ship","𝙻𝙾𝚅𝙴 𝚂𝙷𝙸𝙿"), (".love","𝙻𝙾𝚅𝙴 𝙿𝙴𝚁𝙲𝙴𝙽𝚃")],
            [(".coin","𝙵𝙻𝙸𝙿 𝙲𝙾𝙸𝙽"), (".flip","𝙲𝙾𝙸𝙽 𝙵𝙻𝙸𝙿"),
             (".dice","𝚁𝙾𝙻𝙻 𝙳𝙸𝙲𝙴"), (".roll","𝚁𝙾𝙻𝙻 𝙽𝚄𝙼𝙱𝙴𝚁"),
             (".8ball","𝟾𝙱𝙰𝙻𝙻 𝙵𝚄𝙽"), (".rps","𝚁𝙾𝙲𝙺 𝙿𝙰𝙿𝙴𝚁 𝚂𝙲𝙸")],
        ],
    },
}

def _header_line(cat, offset):
    if cat["type"] == "color":
        strip = _color_strip(cat["start"] + offset, 8)
        left, right = strip[:4], strip[4:8]
    else:
        emojis = cat["emojis"]
        left  = _themed_strip(emojis, offset)
        right = _themed_strip_rev(emojis, offset)
    return f"{left} {cat['icon']} {cat['title']} {cat['icon']} {right}"

def _sep_line(offset):
    return _color_strip(offset, 6)

def build_menu(cat_key, offset=0):
    cat = MENU_DATA[cat_key]
    groups = cat["groups"]

    if cat["type"] == "main":
        header = (
            "╭━━❰ ⚡ 𝐒ᴜᴋᴜɴᴀ ⚡ ❱━━╮\n"
            "┃ 👑 𝐎𝐰𝐧𝐞𝐫 : 𝐒ᴜᴋᴜɴᴀ \n"
            "┃ 📦 𝐂𝐦𝐝𝐬  : 180+ \n"
            "┃ 🔥 𝐏𝐫𝐞𝐟𝐢𝐱 : . (Dot)\n"
            "┣━━❰ 📖 𝐌𝐄𝐍𝐔 ❱━━┫"
        )
        lines = [header]
        for gi, group in enumerate(groups):
            for cmd, desc in group:
                lines.append(f"┃ ➩ {cmd}")
                lines.append(f"┃   └ {desc}")
            if gi < len(groups) - 1:
                lines.append(f"┃ {_sep_line(offset)}")
        lines.append("╰━━━━━━━━━━━━━━━━━╯")
        return "\n".join(lines)

    lines = [_header_line(cat, offset)]
    for gi, group in enumerate(groups):
        for cmd, desc in group:
            lines.append(f"✨ {cmd}")
            lines.append(f" └▶ {desc}")
        if gi < len(groups) - 1:
            lines.append(_sep_line(offset))
    return "\n".join(lines)

_menu_blink_tasks: Dict[tuple, asyncio.Task] = {}

def _stop_menu_blink(chat_id, msg_id=None):
    if msg_id is not None:
        t = _menu_blink_tasks.pop((chat_id, msg_id), None)
        if t:
            try: t.cancel()
            except: pass
    else:
        for k in [k for k in _menu_blink_tasks if k[0] == chat_id]:
            t = _menu_blink_tasks.pop(k, None)
            if t:
                try: t.cancel()
                except: pass

async def _blink_menu(chat_id, msg_id, cat_key):
    offset = 0
    try:
        while True:
            await asyncio.sleep(MENU_BLINK_INTERVAL)
            offset = (offset + 1) % 6
            try:
                await client.edit_message(chat_id, msg_id, build_menu(cat_key, offset))
            except MessageNotModifiedError:
                pass
            except FloodWaitError as fw:
                logging.warning(f"menu blink FloodWait {fw.seconds}s")
                await asyncio.sleep(fw.seconds + 1)
                continue
            except Exception:
                break
    except asyncio.CancelledError:
        pass
    except Exception:
        pass
    finally:
        _menu_blink_tasks.pop((chat_id, msg_id), None)

async def _send_blinking_menu(event, cat_key):
    try:
        msg = await event.reply(build_menu(cat_key, 0))
        _stop_menu_blink(event.chat_id)
        _menu_blink_tasks[(event.chat_id, msg.id)] = asyncio.create_task(
            _blink_menu(event.chat_id, msg.id, cat_key)
        )
    except Exception as e:
        await event.reply(f"⚠️ Menu error: `{str(e)[:100]}`")

@client.on(events.NewMessage(pattern=r'^\.menu$'))
async def menu_cmd(event): await _send_blinking_menu(event, "menu")

@client.on(events.NewMessage(pattern=r'^\.menu1$'))
async def menu1_cmd(event): await _send_blinking_menu(event, "menu1")

@client.on(events.NewMessage(pattern=r'^\.menu2$'))
async def menu2_cmd(event): await _send_blinking_menu(event, "menu2")

@client.on(events.NewMessage(pattern=r'^\.menu3$'))
async def menu3_cmd(event): await _send_blinking_menu(event, "menu3")

@client.on(events.NewMessage(pattern=r'^\.menu4$'))
async def menu4_cmd(event): await _send_blinking_menu(event, "menu4")

@client.on(events.NewMessage(pattern=r'^\.menu5$'))
async def menu5_cmd(event): await _send_blinking_menu(event, "menu5")

@client.on(events.NewMessage(pattern=r'^\.menu6$'))
async def menu6_cmd(event): await _send_blinking_menu(event, "menu6")

@client.on(events.NewMessage(pattern=r'^\.menu7$'))
async def menu7_cmd(event): await _send_blinking_menu(event, "menu7")

@client.on(events.NewMessage(pattern=r'^\.menu8$'))
async def menu8_cmd(event): await _send_blinking_menu(event, "menu8")

@client.on(events.NewMessage(pattern=r'^\.help$'))
async def help_cmd(event): await _send_blinking_menu(event, "menu")

# ═══════════════════════════════════════════════════════
#   FONTS
# ═══════════════════════════════════════════════════════
FONTS_TO_DOWNLOAD = {
    "Anton": "https://github.com/google/fonts/raw/main/ofl/anton/Anton-Regular.ttf",
    "BebasNeue": "https://github.com/google/fonts/raw/main/ofl/bebasneue/BebasNeue-Regular.ttf",
    "Bungee": "https://github.com/google/fonts/raw/main/ofl/bungee/Bungee-Regular.ttf",
    "BlackOpsOne": "https://github.com/google/fonts/raw/main/ofl/blackopsone/BlackOpsOne-Regular.ttf",
    "Bangers": "https://github.com/google/fonts/raw/main/ofl/bangers/Bangers-Regular.ttf",
    "RussoOne": "https://github.com/google/fonts/raw/main/ofl/russoone/RussoOne-Regular.ttf",
    "Staatliches": "https://github.com/google/fonts/raw/main/ofl/staatliches/Staatliches-Regular.ttf",
}
_font_paths: List[str] = []
_fonts_loaded = False

def _download_font(name, url):
    path = os.path.join(FONT_DIR, f"{name}.ttf")
    if os.path.exists(path) and os.path.getsize(path) > 10000:
        try: ImageFont.truetype(path, 40); return path
        except: pass
    try:
        r = requests.get(url, timeout=30, headers={"User-Agent": "Mozilla/5.0"})
        if r.status_code == 200 and len(r.content) > 10000:
            with open(path, "wb") as f: f.write(r.content)
            ImageFont.truetype(path, 40); return path
    except: pass
    return None

def load_all_fonts():
    global _font_paths, _fonts_loaded
    if _fonts_loaded: return _font_paths
    if not PIL_AVAILABLE: return [None]
    for name, url in FONTS_TO_DOWNLOAD.items():
        p = _download_font(name, url)
        if p: _font_paths.append(p)
    for sf in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
               "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
               "arialbd.ttf"]:
        try: ImageFont.truetype(sf, 40); _font_paths.append(sf)
        except: pass
    if not _font_paths: _font_paths = [None]
    _fonts_loaded = True
    return _font_paths

def _get_font(size):
    if not _font_paths: load_all_fonts()
    if not _font_paths or not PIL_AVAILABLE:
        try: return ImageFont.load_default()
        except: return None
    fp = random.choice(_font_paths)
    if fp is None: return ImageFont.load_default()
    try: return ImageFont.truetype(fp, size)
    except: return ImageFont.load_default()

def _find_font_path():
    for p in _font_paths:
        if p and os.path.exists(p): return p
    return None

IMG_HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
    "Accept-Encoding": "gzip, deflate, br",
    "Sec-Fetch-Dest": "document",
    "Sec-Fetch-Mode": "navigate",
    "Sec-Fetch-Site": "none",
    "Sec-Fetch-User": "?1",
    "Upgrade-Insecure-Requests": "1",
}

def _bing_image_search(query):
    url = f"https://www.bing.com/images/search?q={urllib.parse.quote(query)}&form=HDRSC2&first=1&safe=off"
    try:
        r = requests.get(url, headers=IMG_HEADERS, timeout=30)
        urls = re.findall(r'"murl":"(https?://[^"]+?)"', r.text)
        urls += re.findall(r'murl&quot;:&quot;(https?://[^&]+?)&quot;', r.text)
        return [u for u in set(urls) if any(x in u.lower() for x in [".jpg", ".jpeg", ".png", ".webp"])]
    except: return []

def _pinterest_html(query):
    url = f"https://in.pinterest.com/search/pins/?q={urllib.parse.quote(query)}"
    try:
        r = requests.get(url, headers=IMG_HEADERS, timeout=30)
        urls = re.findall(r'https://i\.pinimg\.com/[^\s"\\]+\.(?:jpg|jpeg|png|webp)', r.text)
        return list(set(u for u in urls if "/originals/" in u or "/736x/" in u or "/564x/" in u))
    except: return []

def _age_to_word(age):
    if age <= 0: return ""
    if age <= 2: return "baby"
    if age <= 4: return "toddler"
    if age <= 12: return "kid"
    if age <= 18: return "teenage"
    if age <= 25: return "young"
    if age <= 45: return "adult"
    return "old"

def _build_logo_queries(gender, age):
    g = "boy" if gender == "boy" else "girl"
    aw = _age_to_word(age)
    if aw:
        return [f"{aw} {g} portrait photography", f"{age} year old {g} dp",
                f"{aw} {g} stylish photo", f"{g} {age} attitude dp"]
    return [f"stylish {g} portrait", f"{g} attitude dp hd",
            f"handsome {g}" if gender == "boy" else f"beautiful {g}"]

def _fetch_best_image(queries, min_size=5000, min_wh=250):
    random.shuffle(queries)
    all_imgs = []
    for q in queries[:4]:
        try:
            imgs = _bing_image_search(q)
            if imgs:
                all_imgs.extend(imgs)
                if len(all_imgs) >= 25: break
        except: pass
    if len(all_imgs) < 8:
        for q in queries[:3]:
            try:
                imgs = _pinterest_html(q)
                if imgs: all_imgs.extend(imgs)
                if len(all_imgs) >= 20: break
            except: pass
    if not all_imgs:
        for q in queries:
            try:
                imgs = _bing_image_search(q)
                if imgs: all_imgs.extend(imgs)
            except: pass
    if not all_imgs: raise Exception("Koi image nahi mili.")
    all_imgs = list(set(all_imgs)); random.shuffle(all_imgs)
    for u in all_imgs[:15]:
        try:
            r = requests.get(u, headers={**IMG_HEADERS, "Referer": "https://www.bing.com/"}, timeout=20)
            data = r.content
            if len(data) < min_size: continue
            im = Image.open(BytesIO(data)); w, h = im.size
            if w < min_wh or h < min_wh: continue
            return u, data
        except: continue
    raise Exception("Image download fail. Dobara try karo.")

def fetch_random_image(gender="boy", age=0):
    return _fetch_best_image(_build_logo_queries(gender, age))

def fetch_famous_image(term):
    return _fetch_best_image([
        f"{term} famous", f"famous {term}", f"{term} hd portrait",
        f"{term} wallpaper", f"{term} 4k"
    ], min_size=8000, min_wh=300)

def _center_pos(draw, text, font, W, H, sw=0):
    bb = draw.textbbox((0, 0), text, font=font, stroke_width=sw)
    return (W - (bb[2]-bb[0]))//2 - bb[0], (H - (bb[3]-bb[1]))//2 - bb[1], bb[2]-bb[0], bb[3]-bb[1]

def _style_glow_red(draw, t, f, x, y):
    for r in range(20, 0, -2):
        for dx, dy in [(r,0),(-r,0),(0,r),(0,-r)]:
            draw.text((x+dx, y+dy), t, font=f, fill=(220,20,20,50))
    draw.text((x+6, y+6), t, font=f, fill=(0,0,0,240))
    draw.text((x, y), t, font=f, fill=(255,255,255,255), stroke_width=8, stroke_fill=(200,10,10))

def _style_split(draw, t, f, x, y):
    draw.text((x+6, y+6), t, font=f, fill=(0,0,0,240))
    draw.text((x, y), t, font=f, fill=(255,255,255,255), stroke_width=9, stroke_fill=(0,0,0))
    if t: draw.text((x, y), t[0], font=f, fill=(220,20,20,255), stroke_width=9, stroke_fill=(0,0,0))

def _style_bloody(draw, t, f, x, y, tw, th):
    for _ in range(80):
        dx, dy = random.randint(-60, tw+60), random.randint(-60, th+60)
        r = random.randint(2, 12)
        draw.ellipse([x+dx-r, y+dy-r, x+dx+r, y+dy+r], fill=(170,5,5,200))
    draw.text((x+7, y+7), t, font=f, fill=(0,0,0,245))
    draw.text((x, y), t, font=f, fill=(225,15,15,255), stroke_width=8, stroke_fill=(0,0,0))

def _style_shadow(draw, t, f, x, y):
    for off in range(20, 0, -2):
        draw.text((x+off, y+off), t, font=f, fill=(180,10,10,80))
    draw.text((x+10, y+10), t, font=f, fill=(215,15,15,250))
    draw.text((x, y), t, font=f, fill=(255,255,255,255), stroke_width=8, stroke_fill=(0,0,0))

def _style_metal(draw, t, f, x, y):
    for r in range(20, 0, -2):
        for dx in range(-r, r+1, 3):
            for dy in range(-r, r+1, 3):
                if abs(dx)+abs(dy) >= r-3:
                    draw.text((x+dx, y+dy), t, font=f, fill=(190,20,20,55))
    draw.text((x+6, y+6), t, font=f, fill=(15,15,25,235))
    draw.text((x, y), t, font=f, fill=(240,240,250,255), stroke_width=6, stroke_fill=(20,20,30))

def _style_neon(draw, t, f, x, y):
    for r in range(18, 0, -2):
        for dx, dy in [(r,0),(-r,0),(0,r),(0,-r)]:
            draw.text((x+dx, y+dy), t, font=f, fill=(255,0,60,60))
    draw.text((x, y), t, font=f, fill=(255,255,255,255), stroke_width=14, stroke_fill=(210,5,35))
    draw.text((x, y), t, font=f, fill=(255,255,255,255), stroke_width=3, stroke_fill=(255,255,255))

def _style_fire(draw, t, f, x, y):
    for r in range(25, 0, -2):
        for dx, dy in [(r,0),(-r,0),(0,r),(0,-r)]:
            draw.text((x+dx, y+dy), t, font=f, fill=(255,90,0,55))
    draw.text((x+6, y+6), t, font=f, fill=(140,20,0,240))
    draw.text((x, y), t, font=f, fill=(255,230,100,255), stroke_width=8, stroke_fill=(160,25,0))

def _style_cyber(draw, t, f, x, y):
    for r in range(20, 0, -2):
        for dx, dy in [(r,0),(-r,0),(0,r),(0,-r)]:
            draw.text((x+dx, y+dy), t, font=f, fill=(0,220,220,60))
    draw.text((x+5, y+5), t, font=f, fill=(0,0,0,240))
    draw.text((x, y), t, font=f, fill=(220,250,255,255), stroke_width=6, stroke_fill=(0,80,100))

def _style_gold(draw, t, f, x, y):
    for r in range(22, 0, -2):
        for dx, dy in [(r,0),(-r,0),(0,r),(0,-r)]:
            draw.text((x+dx, y+dy), t, font=f, fill=(230,180,40,55))
    draw.text((x+6, y+6), t, font=f, fill=(0,0,0,240))
    draw.text((x, y), t, font=f, fill=(255,255,255,255), stroke_width=7, stroke_fill=(180,130,20))

def _style_double(draw, t, f, x, y):
    draw.text((x+7, y+7), t, font=f, fill=(0,0,0,240))
    draw.text((x, y), t, font=f, fill=(220,10,10,255), stroke_width=12, stroke_fill=(220,10,10))
    draw.text((x, y), t, font=f, fill=(255,255,255,255), stroke_width=7, stroke_fill=(255,255,255))
    draw.text((x, y), t, font=f, fill=(200,10,10,255), stroke_width=3, stroke_fill=(200,10,10))

LOGO_STYLES = [
    ("glow_red", _style_glow_red), ("split", _style_split),
    ("bloody", _style_bloody), ("shadow", _style_shadow),
    ("metal", _style_metal), ("neon", _style_neon),
    ("fire", _style_fire), ("cyber", _style_cyber),
    ("gold", _style_gold), ("double", _style_double),
]

def create_logo(img_bytes, name, out_path, darken=0.65):
    if not PIL_AVAILABLE: raise Exception("Pillow not installed")
    img = Image.open(BytesIO(img_bytes)).convert("RGB")
    W, H = img.size; T = 1080
    if W < H: nw, nh = T, int(H*(T/W))
    else: nh, nw = T, int(W*(T/H))
    img = img.resize((nw, nh), Image.LANCZOS)
    if nw > nh:
        left = (nw - T)//2; img = img.crop((left, 0, left+T, nh))
    else:
        top = (nh - T)//2; img = img.crop((0, top, nw, top+T))
    img = ImageEnhance.Brightness(img).enhance(darken)
    img = ImageEnhance.Contrast(img).enhance(1.15)
    vig = Image.new("L", (T, T), 0)
    vd = ImageDraw.Draw(vig); max_r = int((T*T+T*T)**0.5/2); cx = cy = T//2
    for i in range(40):
        a = int(140*(i/40))
        vd.ellipse([cx-max_r+i*4, cy-max_r+i*4, cx+max_r-i*4, cy+max_r-i*4], fill=255-a)
    vig = vig.filter(ImageFilter.GaussianBlur(80))
    black = Image.new("RGB", (T, T), (0,0,0))
    img = Image.composite(img, black, vig).convert("RGBA")
    draw = ImageDraw.Draw(img, "RGBA")
    text = name.upper().strip()
    size = int(T*0.26); font = _get_font(size)
    tmp = Image.new("RGB", (10, 10)); td = ImageDraw.Draw(tmp)
    while size > 50:
        bb = td.textbbox((0, 0), text, font=font, stroke_width=10)
        if bb[2]-bb[0] < T-100: break
        size -= 8; font = _get_font(size)
    x, y, tw_, th_ = _center_pos(draw, text, font, T, T, sw=10)
    sname, sfn = random.choice(LOGO_STYLES)
    try:
        if sname == "bloody": sfn(draw, text, font, x, y, tw_, th_)
        else: sfn(draw, text, font, x, y)
    except:
        draw.text((x, y), text, font=font, fill=(255,255,255), stroke_width=8, stroke_fill=(200,10,10))
    img.convert("RGB").save(out_path, "JPEG", quality=95)
    return out_path

def _sticker_static(sticker_bytes, naam):
    img = Image.open(BytesIO(sticker_bytes)).convert("RGBA")
    W, H = img.size; T = 512
    if W >= H: nw, nh = T, max(1, int(H*T/W))
    else: nh, nw = T, max(1, int(W*T/H))
    img = img.resize((nw, nh), Image.LANCZOS)
    canvas = Image.new("RGBA", (T, T), (0,0,0,0))
    canvas.paste(img, ((T-nw)//2, (T-nh)//2), img)
    draw = ImageDraw.Draw(canvas, "RGBA")
    text = naam.upper().strip()
    size = int(T*0.16); font = _get_font(size)
    tmp = Image.new("RGBA", (10, 10)); td = ImageDraw.Draw(tmp)
    while size > 18:
        bb = td.textbbox((0, 0), text, font=font, stroke_width=6)
        if bb[2]-bb[0] < T-30: break
        size -= 4; font = _get_font(size)
    bb = draw.textbbox((0, 0), text, font=font, stroke_width=6)
    x = (T-(bb[2]-bb[0]))//2 - bb[0]; y = T-(bb[3]-bb[1])-25 - bb[1]
    draw.text((x+3, y+3), text, font=font, fill=(0,0,0,180), stroke_width=6, stroke_fill=(0,0,0,180))
    draw.text((x, y), text, font=font, fill=(255,255,255,255), stroke_width=6, stroke_fill=(200,10,10,255))
    out = BytesIO(); canvas.save(out, "WEBP", quality=95, method=6); out.seek(0)
    return out

def _has_ffmpeg():
    try: return subprocess.run(["ffmpeg","-version"], capture_output=True, timeout=5).returncode == 0
    except: return False

HAS_FFMPEG = _has_ffmpeg()

def _sticker_video(webm_bytes, naam):
    if not HAS_FFMPEG: raise Exception("ffmpeg missing")
    fp = _find_font_path()
    if not fp: raise Exception("Font nahi mila")
    text = naam.upper().strip()
    size = 60
    tmp = Image.new("RGBA", (10, 10)); tdr = ImageDraw.Draw(tmp)
    while size > 14:
        f = _get_font(size)
        bb = tdr.textbbox((0, 0), text, font=f, stroke_width=6)
        if bb[2] - bb[0] < 480: break
        size -= 4
    with tempfile.TemporaryDirectory() as td:
        inp = os.path.join(td, "in.webm"); out = os.path.join(td, "out.webm"); tf = os.path.join(td, "t.txt")
        open(inp, "wb").write(webm_bytes)
        open(tf, "w", encoding="utf-8").write(text)
        fp_esc = fp.replace("'", "'\\''")
        vf = f"drawtext=fontfile='{fp_esc}':textfile='{tf}':fontcolor=white:fontsize={size}:borderw=4:bordercolor=red:x=(w-text_w)/2:y=h-text_h-20"
        r = subprocess.run(["ffmpeg", "-y", "-i", inp, "-vf", vf, "-c:v", "libvpx-vp9",
                            "-pix_fmt", "yuva420p", "-b:v", "250k", "-crf", "38", "-an", "-t", "3", out],
                           capture_output=True, timeout=90)
        if r.returncode != 0: raise Exception(f"ffmpeg fail: {r.stderr.decode(errors='ignore')[-150:]}")
        data = open(out, "rb").read()
        if len(data) > 500*1024: raise Exception(f"Output bada ({len(data)//1024}KB)")
        return BytesIO(data)

def _sticker_tgs(tgs_bytes, naam):
    if not HAS_RLOTTIE: raise Exception("pip install rlottie-python")
    if not HAS_FFMPEG: raise Exception("ffmpeg missing")
    anim = LottieAnimation.from_data(gzip.decompress(tgs_bytes).decode("utf-8"))
    total = min(anim.lottie_animation_get_totalframe(), 180)
    fps = int(round(anim.lottie_animation_get_framerate() or 30))
    with tempfile.TemporaryDirectory() as td:
        for i in range(total):
            pil = anim.render_pillow_frame(frame_num=i).convert("RGBA")
            w, h = pil.size
            if w != 512 or h != 512:
                if w >= h: nw, nh = 512, max(1, int(h*512/w))
                else: nh, nw = 512, max(1, int(w*512/h))
                pil = pil.resize((nw, nh), Image.LANCZOS)
                c = Image.new("RGBA", (512, 512), (0,0,0,0))
                c.paste(pil, ((512-nw)//2, (512-nh)//2), pil); pil = c
            draw = ImageDraw.Draw(pil, "RGBA")
            text = naam.upper().strip()
            size = int(512*0.16); font = _get_font(size)
            tmp = Image.new("RGBA", (10, 10)); tdr = ImageDraw.Draw(tmp)
            while size > 14:
                bb = tdr.textbbox((0, 0), text, font=font, stroke_width=6)
                if bb[2]-bb[0] < 512-30: break
                size -= 4; font = _get_font(size)
            bb = draw.textbbox((0, 0), text, font=font, stroke_width=6)
            x, y = (512-(bb[2]-bb[0]))//2 - bb[0], 512-(bb[3]-bb[1])-25 - bb[1]
            draw.text((x+3, y+3), text, font=font, fill=(0,0,0,180), stroke_width=6, stroke_fill=(0,0,0,180))
            draw.text((x, y), text, font=font, fill=(255,255,255,255), stroke_width=6, stroke_fill=(200,10,10,255))
            pil.save(os.path.join(td, f"f_{i:05d}.png"), "PNG")
        out = os.path.join(td, "out.webm")
        r = subprocess.run(["ffmpeg", "-y", "-framerate", str(fps), "-i", os.path.join(td, "f_%05d.png"),
                            "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "250k",
                            "-crf", "38", "-an", "-t", "3", out],
                           capture_output=True, timeout=120)
        if r.returncode != 0: raise Exception(f"ffmpeg fail: {r.stderr.decode(errors='ignore')[-150:]}")
        data = open(out, "rb").read()
        if len(data) > 500*1024: raise Exception(f"Output bada ({len(data)//1024}KB)")
        return BytesIO(data)

# ═══════════════════════════════════════════════════════
#   FUN CONTENT CONSTANTS
# ═══════════════════════════════════════════════════════
ROASTS = [
    "Tera face dekh ke Google bhi bolta hai '404 Not Found' 😂",
    "Tu itna slow hai ki WiFi bhi tujhse faster hai 🐌",
    "Tere jaisa banda dekh ke mirror bhi sharma jata hai 🪞",
    "Tu wo hai jise dekh ke Alexa bhi 'Sorry' bolti hai 🤖",
    "Teri personality Windows Vista jaisi hai — purani aur useless 💀",
]
SHAYARI = [
    "Dil ki baat labon pe na laao,\nJo tumhe chahe use jaanne do,\nMohabbat me koi jaldi nahi hoti,\nThoda waqt do, khud aa jayenge ❤️",
    "Zindagi ek kitaab hai,\nHar panne pe naya sabaq,\nPadhte raho, seekhte raho,\nKabhi rukna mat 📖",
    "Chand ko dekh ke tare jalte hain,\nTumhe dekh ke hum pagal hote hain 🌙",
]
FLIRT_SHAYARI = [
    "Teri smile dekh ke lagta hai,\nChand bhi sharma gaya hoga 🌙\nTu paas aaye to lage,\nSara jahan mil gaya hoga 💕",
    "Dil ne kaha dhadakna zaroori hai,\nTumse milna bhi zaroori hai,\nAgar tum na ho to kya hoga,\nTumhara hona hi to zaroori hai ❤️",
]
JOKES = [
    "Teacher: 2+2 kitna?\nStudent: 4\nTeacher: Shabash! Ab 4+4?\nStudent: Sir 44 😂",
    "Wife: Mujhe surprise do!\nHusband: Tum aaj bhi sundar lag rahi ho 😂",
]
QUOTES = [
    "✨ 'Sapne wo nahi jo sote hue dekhte ho, sapne wo hain jo tumhe sone nahi dete' — APJ Abdul Kalam",
    "💪 'Kamyabi ka raaz hai — shuru karna aur laga rehna'",
]
TRUTHS = [
    "Tumne kabhi kisi ko secretly block kiya hai? 🤐",
    "Tumhari sabse embarrassing moment kya thi? 😳",
]
DARES = [
    "Apni photo bhej 10 sec me 📸",
    "5 log ko msg kar 'I love you' 💌",
]

async def _sender_name(event):
    try:
        s = await event.get_sender()
        return getattr(s, 'first_name', 'You') or 'You'
    except: return 'You'

async def _resolve_target_tele(event, args=None):
    if event.is_reply:
        r = await event.get_reply_message()
        try:
            u = await r.get_sender(); return u.first_name or "User"
        except: return None
    if args: return " ".join(args)
    return None

# ═══════════════════════════════════════════════════════
#   BASIC TOOLS
# ═══════════════════════════════════════════════════════
@client.on(events.NewMessage(pattern=r"^\.id$"))
async def get_id(event):
    if event.is_reply:
        msg = await event.get_reply_message()
        await event.reply(f"🆔 User ID: `{msg.sender_id}`\n💬 Chat ID: `{event.chat_id}`")
    else: await event.reply(f"💬 Chat ID: `{event.chat_id}`")

@client.on(events.NewMessage(pattern=r"^\.dc$"))
async def dc(event):
    if event.is_reply:
        msg = await event.get_reply_message()
        user = await event.client.get_entity(msg.sender_id)
    else: user = await event.client.get_me()
    dc_id = user.photo.dc_id if hasattr(user, 'photo') and user.photo else "No profile photo"
    await event.reply(f"📡 DC ID: `{dc_id}`")

@client.on(events.NewMessage(pattern=r'^\.google\s+(.+)'))
async def google_search_cmd(event):
    query = event.pattern_match.group(1).strip()
    status = await event.reply(f"🔍 Searching: `{query}`...")
    if not GOOGLE_SEARCH_AVAILABLE: return await status.edit("❌ `pip install googlesearch-python`")
    try:
        results = list(search(query, num_results=5))
        if not results: return await status.edit(f"❌ No results")
        text = f"🔎 Results for `{query}`\n\n" + "\n".join(f"{i}. {u}" for i, u in enumerate(results, 1))
        await status.edit(text)
    except Exception as e: await status.edit(f"❌ {str(e)[:100]}")

@client.on(events.NewMessage(pattern=r'^\.ping$'))
async def ping_cmd(event):
    start = time.time()
    msg = await event.reply("🏓 Pong!")
    await msg.edit(f"🏓 Pong! `{round((time.time()-start)*1000)}ms`")

@client.on(events.NewMessage(pattern=r'^\.uptime$'))
async def uptime_cmd(event):
    diff = datetime.now() - START_TIME
    s = f"🕐 Uptime: "
    if diff.days: s += f"{diff.days}d "
    s += f"{diff.seconds // 3600}h {(diff.seconds % 3600) // 60}m {diff.seconds % 60}s"
    await event.reply(s)

# ═══════════════════════════════════════════════════════
#   FOLDER
# ═══════════════════════════════════════════════════════
@client.on(events.NewMessage(pattern=r'^\.folder\s+(\d+)\s+(\S+)\s+(\d+)$'))
async def cmd_folder(event):
    gc_count = int(event.pattern_match.group(1))
    gc_name  = event.pattern_match.group(2)
    bot_count = int(event.pattern_match.group(3))
    if gc_count < 1 or gc_count > 50: return await event.reply("❌ 1-50")
    if bot_count < 0 or bot_count > len(bots_state["bots_list"]):
        return await event.reply(f"❌ 0-{len(bots_state['bots_list'])}")
    status = await event.reply(f"⏳ Folder: `{gc_name}` × `{gc_count}` GCs")
    bots_to_add = bots_state["bots_list"][:bot_count]
    created_peers = []
    rights = ChatAdminRights(post_messages=True, change_info=True, delete_messages=True,
                              ban_users=True, invite_users=True, pin_messages=True,
                              add_admins=False, manage_call=True)
    for i in range(gc_count):
        title = f"{gc_name}{i+1}"
        try:
            await status.edit(f"⏳ GC {i+1}/{gc_count}: `{title}`")
            result = await client(functions.channels.CreateChannelRequest(
                title=title, about="Arya Groups", megagroup=True))
            new_channel = result.chats[0]
            for b_u in bots_to_add:
                try:
                    be = await client.get_input_entity(b_u)
                    await client(functions.channels.InviteToChannelRequest(
                        channel=new_channel, users=[be]))
                    await asyncio.sleep(SAFE_ADD_DELAY)
                    await client(functions.channels.EditAdminRequest(
                        channel=new_channel, user_id=be, admin_rights=rights, rank="Admin"))
                    await asyncio.sleep(SAFE_PROMOTE_DELAY)
                except: pass
            created_peers.append(utils.get_input_peer(new_channel))
            await asyncio.sleep(2)
        except Exception as e:
            await event.reply(f"❌ GC {i+1}: `{e}`")
    if not created_peers: return await status.edit("❌ No groups created")
    try:
        filters = await client(functions.messages.GetDialogFiltersRequest())
        existing = [f.id for f in filters.filters if hasattr(f, 'id')]
        new_id = max(existing) + 1 if existing else 2
        await client(functions.messages.UpdateDialogFilterRequest(
            id=new_id, filter=DialogFilter(
                title=gc_name, pinned_peers=created_peers, include_peers=created_peers,
                exclude_peers=[], contacts=False, non_contacts=False,
                groups=True, broadcasts=False, bots=False,
                exclude_muted=False, exclude_read=False, exclude_archived=False)))
        await status.edit(f"✅ **Folder `{gc_name}` CREATED**\n💬 Groups: `{len(created_peers)}`\n🤖 Bots/GC: `{bot_count}`")
    except Exception as e: await status.edit(f"❌ Folder fail: `{e}`")

# ═══════════════════════════════════════════════════════
#   SAFE
# ═══════════════════════════════════════════════════════
@client.on(events.NewMessage(pattern=r'^\.safe(?:\s|$)'))
async def safe_cmd(event):
    args = event.text.strip().split()[1:]
    if not args and not event.is_reply: return await event.respond(f"🛡️ Safe: {len(state.safe_users)}")
    if event.is_reply:
        r = await event.get_reply_message(); s = await r.get_sender()
        state.add_safe_user(r.sender_id, getattr(s, 'username', None))
        return await event.respond("✅ Protected")
    for a in args:
        try:
            u = await client.get_entity(a.lstrip('@'))
            state.add_safe_user(u.id, getattr(u, 'username', None))
        except: pass
    await event.respond(f"✅ Protected {len(args)}")

@client.on(events.NewMessage(pattern=r'^\.unsafe$'))
async def unsafe_cmd(event):
    if event.is_reply:
        r = await event.get_reply_message()
        if r.sender_id in state.safe_users:
            state.safe_users.discard(r.sender_id); state.save_safe_users()
            return await event.respond("⚠️ Removed!")
    await event.respond("Reply with `.unsafe`")

@client.on(events.NewMessage(pattern=r'^\.safelist$'))
async def safelist_cmd(event):
    if not state.safe_users: return await event.respond("📭 Empty!")
    m = f"🛡️ Safe ({len(state.safe_users)}):\n"
    for uid in list(state.safe_users)[:20]:
        try:
            u = await client.get_entity(uid); m += f"• {u.first_name} (`{uid}`)\n"
        except: m += f"• `{uid}`\n"
    await event.respond(m)

@client.on(events.NewMessage(pattern=r'^\.clearsafe$'))
async def clearsafe_cmd(event):
    n = len(state.safe_users); state.safe_users.clear(); state.save_safe_users()
    await event.respond(f"✅ Cleared {n}")

# ═══════════════════════════════════════════════════════
#   ADMIN
# ═══════════════════════════════════════════════════════
@client.on(events.NewMessage(pattern=r'^\.ban$'))
async def ban_cmd(event):
    if not await is_user_admin(client, event.chat_id, event.sender_id): return await event.respond("❌ Admin only!")
    if not event.is_reply: return await event.respond("Reply to user")
    r = await event.get_reply_message(); u = await r.get_sender()
    if is_owner(u.id): return await event.respond("❌ Owner!")
    try:
        await client.kick_participant(event.chat_id, u); _invalidate_admin_cache(event.chat_id)
        await event.respond("✅ Banned!")
    except Exception as e: await event.respond(f"❌ {str(e)[:100]}")

@client.on(events.NewMessage(pattern=r'^\.unban\s+(.+)'))
async def unban_cmd(event):
    try:
        u = await client.get_entity(event.pattern_match.group(1))
        await client.edit_permissions(event.chat_id, u, send_messages=True, view_messages=True)
        _invalidate_admin_cache(event.chat_id)
        await event.respond("✅ Unbanned!")
    except Exception as e: await event.respond(f"❌ {str(e)[:100]}")

@client.on(events.NewMessage(pattern=r'^\.kick$'))
async def kick_cmd(event):
    if not await is_user_admin(client, event.chat_id, event.sender_id): return await event.respond("❌ Admin only!")
    if not event.is_reply: return await event.respond("Reply to user")
    r = await event.get_reply_message(); u = await r.get_sender()
    if is_owner(u.id): return await event.respond("❌ Owner!")
    try:
        await client.kick_participant(event.chat_id, u); _invalidate_admin_cache(event.chat_id)
        await event.respond("👢 Kicked!")
    except Exception as e: await event.respond(f"❌ {str(e)[:100]}")

@client.on(events.NewMessage(pattern=r'^\.promote$'))
async def promote_cmd(event):
    if not await is_user_admin(client, event.chat_id, event.sender_id): return await event.respond("❌ Admin only!")
    if not event.is_reply: return await event.respond("Reply to user")
    r = await event.get_reply_message(); u = await r.get_sender()
    rights = ChatAdminRights(change_info=True, delete_messages=True, ban_users=True,
        invite_users=True, pin_messages=True, add_admins=False, manage_call=True)
    try:
        await client.edit_admin(event.chat_id, u, rights, rank="Admin")
        _invalidate_admin_cache(event.chat_id, u.id)
        await event.respond("👑 Promoted!")
    except Exception as e: await event.respond(f"❌ {str(e)[:100]}")

@client.on(events.NewMessage(pattern=r'^\.demote$'))
async def demote_cmd(event):
    if not await is_user_admin(client, event.chat_id, event.sender_id): return await event.respond("❌ Admin only!")
    if not event.is_reply: return await event.respond("Reply to user")
    r = await event.get_reply_message(); u = await r.get_sender()
    rights = ChatAdminRights()
    try:
        await client.edit_admin(event.chat_id, u, rights)
        _invalidate_admin_cache(event.chat_id, u.id)
        await event.respond("📉 Demoted!")
    except Exception as e: await event.respond(f"❌ {str(e)[:100]}")

@client.on(events.NewMessage(pattern=r'^\.pin$'))
async def pin_cmd(event):
    if not await is_user_admin(client, event.chat_id, event.sender_id): return await event.respond("❌ Admin only!")
    if event.is_reply:
        r = await event.get_reply_message()
        try: await client.pin_message(event.chat_id, r.id); await event.respond("📌 Pinned!")
        except Exception as e: await event.respond(f"❌ {str(e)[:100]}")

@client.on(events.NewMessage(pattern=r'^\.unpin$'))
async def unpin_cmd(event):
    try: await client.unpin_message(event.chat_id); await event.respond("📌 Unpinned!")
    except Exception as e: await event.respond(f"❌ {str(e)[:100]}")

@client.on(events.NewMessage(pattern=r'^\.pinall$'))
async def pinall_cmd(event):
    count = 0
    async for msg in client.iter_messages(event.chat_id, limit=50):
        try: await client.pin_message(event.chat_id, msg.id); count += 1; await asyncio.sleep(0.5)
        except: pass
    await event.respond(f"📌 Pinned {count}")

@client.on(events.NewMessage(pattern=r'^\.unpinall$'))
async def unpinall_cmd(event):
    try: await client.unpin_message(event.chat_id, all=True); await event.respond("📌 Unpinned all!")
    except Exception as e: await event.respond(f"❌ {str(e)[:100]}")

@client.on(events.NewMessage(pattern=r'^\.slowmode\s+(\d+)$'))
async def slowmode_cmd(event):
    try:
        d = int(event.pattern_match.group(1))
        await client.edit_admin(event.chat_id, 'me', slowmode_delay=d)
        await event.respond(f"⏱️ Slow: {d}s")
    except Exception as e: await event.respond(f"❌ {str(e)[:100]}")

@client.on(events.NewMessage(pattern=r'^\.lock$'))
async def lock_cmd(event):
    try:
        await client.edit_permissions(event.chat_id, None, send_messages=False)
        await event.respond("🔒 Locked!")
    except Exception as e: await event.respond(f"❌ {str(e)[:100]}")

@client.on(events.NewMessage(pattern=r'^\.unlock$'))
async def unlock_cmd(event):
    try:
        await client.edit_permissions(event.chat_id, None, send_messages=True)
        await event.respond("🔓 Unlocked!")
    except Exception as e: await event.respond(f"❌ {str(e)[:100]}")

@client.on(events.NewMessage(pattern=r"^\.purge$"))
async def purge(event):
    if not event.is_reply: return await event.reply("Reply to msg")
    r = await event.get_reply_message()
    ids = list(range(r.id, event.message.id + 1))
    if len(ids) <= 1: return await event.reply("No messages")
    for i in range(0, len(ids), 100):
        await client.delete_messages(event.chat_id, ids[i:i+100]); await asyncio.sleep(0.1)
    await event.reply("✅ Purged")

@client.on(events.NewMessage(pattern=r'^\.leave$'))
async def leave_cmd(event):
    chat = await event.get_chat(); title = getattr(chat, 'title', 'chat')
    await event.respond(f"👋 Leaving {title}...")
    await asyncio.sleep(0.5); await client.delete_dialog(event.chat_id)

# ═══════════════════════════════════════════════════════
#   PM ASSISTANT HANDLERS
# ═══════════════════════════════════════════════════════
@client.on(events.NewMessage(incoming=True, func=lambda e: e.is_private))
async def assistant_handler(event):
    try: await assistant.handle_message(event)
    except Exception as e: logging.debug(f"assistant_handler: {e}")

@client.on(events.NewMessage(pattern=r"^\.(?:a|approve)$"))
async def approve_cmd(event):
    uid = str(event.chat_id if event.is_private else (await event.get_reply_message()).sender_id) if event.is_private or event.is_reply else None
    if not uid: return await event.reply("Reply to approve")
    if uid not in assistant.data["approved_users"]: assistant.data["approved_users"].append(uid)
    assistant.data["warnings"].pop(uid, None); assistant._save()
    await assistant.send_message(event, "approved")

@client.on(events.NewMessage(pattern=r"^\.(?:da|disapprove)$"))
async def disapprove_cmd(event):
    uid = str(event.chat_id if event.is_private else (await event.get_reply_message()).sender_id) if event.is_private or event.is_reply else None
    if not uid: return await event.reply("Reply to disapprove")
    assistant.data["approved_users"] = [u for u in assistant.data["approved_users"] if u != uid]
    assistant.data["warnings"][uid] = 0; assistant._save()
    await assistant.send_message(event, "disapproved")

@client.on(events.NewMessage(pattern=r"^\.listapproved$"))
async def list_approved_cmd(event):
    ap = assistant.data["approved_users"]
    if not ap: return await event.reply("No approved")
    m = "Approved:\n"
    for uid in ap:
        info = assistant.data["users"].get(uid, {})
        m += f"• {info.get('name','Unknown')} (`{uid}`)\n"
    await event.reply(m)

@client.on(events.NewMessage(pattern=r"^\.setpermitpic$"))
async def set_permit_pic_cmd(event):
    if event.reply_to_msg_id:
        msg = await event.get_reply_message()
        if msg.media:
            path = await client.download_media(msg, file=os.path.join(str(MEDIA_CACHE_DIR), "permit_pic.jpg"))
            assistant.data["config"]["pmpermit_pic"] = path
            assistant.data["config"]["use_pic"] = True
            assistant._save()
            return await event.reply("✅ Set")
    await event.reply("Reply to image")

@client.on(events.NewMessage(pattern=r"^\.togglepermitpic$"))
async def toggle_permit_pic_cmd(event):
    cfg = assistant.data["config"]; cfg["use_pic"] = not cfg.get("use_pic", True)
    assistant._save(); await event.reply(f"✅ Pic {'ON' if cfg['use_pic'] else 'OFF'}")

@client.on(events.NewMessage(pattern=r"^\.block$"))
async def block_cmd(event):
    uid = str(event.chat_id if event.is_private else (await event.get_reply_message()).sender_id) if event.is_private or event.is_reply else None
    if not uid: return await event.reply("Reply to block")
    assistant.data["approved_users"] = [u for u in assistant.data["approved_users"] if u != uid]
    assistant.data["warnings"].pop(uid, None); assistant.data["user_states"].pop(uid, None)
    assistant._save(); await client(BlockRequest(int(uid))); await event.reply("🚫 Blocked")

@client.on(events.NewMessage(incoming=True, func=lambda e: e.is_private))
async def pm_delete_handler(event):
    if pm_delete_enabled and not is_owner(event.sender_id):
        try: await event.delete()
        except: pass

@client.on(events.NewMessage(pattern=r'^\.pmdel$'))
async def pm_delete_cmd(event):
    global pm_delete_enabled
    pm_delete_enabled = True; save_pm_delete()
    await event.respond("📬 PM DELETE ON")

@client.on(events.NewMessage(pattern=r'^\.pmdeloff$'))
async def pm_delete_off_cmd(event):
    global pm_delete_enabled
    pm_delete_enabled = False; save_pm_delete()
    await event.respond("✅ PM DELETE OFF")

@client.on(events.NewMessage(incoming=True))
async def admin_only_handler(event):
    chat_id = event.chat_id
    if admin_only_chats.get(chat_id, False) and not event.is_private:
        try:
            if event.sender_id and not await is_user_admin(client, chat_id, event.sender_id) and not is_owner(event.sender_id):
                await event.delete()
        except: pass

@client.on(events.NewMessage(pattern=r'^\.adminonly$'))
async def admin_only_cmd(event):
    if event.is_private: return await event.respond("Groups only!")
    admin_only_chats[event.chat_id] = True; save_admin_only()
    await event.respond("🔒 ADMIN ONLY ON")

@client.on(events.NewMessage(pattern=r'^\.adminoff$'))
async def admin_off_cmd(event):
    if event.chat_id in admin_only_chats:
        del admin_only_chats[event.chat_id]; save_admin_only()
    await event.respond("🔓 OFF")

# ═══════════════════════════════════════════════════════
#   BOT MANAGER
# ═══════════════════════════════════════════════════════
@client.on(events.NewMessage(pattern=r'^\.listbots$'))
async def list_bots_cmd(event):
    if not bots_state["bots_list"]: return await event.respond("❌ Empty")
    await event.respond(f"🤖 Bots ({len(bots_state['bots_list'])}):\n" + "\n".join(f"• @{b}" for b in bots_state["bots_list"]))

@client.on(events.NewMessage(pattern=r'^\.addlist\s+(.+)'))
async def addlist_cmd(event):
    b = event.pattern_match.group(1).strip().replace("@", "")
    if b not in bots_state["bots_list"]:
        bots_state["bots_list"].append(b); save_bot_list()
        await event.respond(f"✅ Added @{b}")
    else: await event.respond("⚠️ Already")

@client.on(events.NewMessage(pattern=r'^\.delbot\s+(.+)'))
async def delbot_cmd(event):
    b = event.pattern_match.group(1).strip().replace("@", "")
    if b in bots_state["bots_list"]:
        bots_state["bots_list"].remove(b); save_bot_list()
        await event.respond(f"✅ Removed @{b}")
    else: await event.respond("❌ Not found")

@client.on(events.NewMessage(pattern=r'^\.addbots$'))
async def add_bots_cmd(event):
    try: full_chat = await client.get_entity(event.chat_id)
    except Exception as e: return await event.respond(f"❌ {e}")
    status = await event.respond(f"⏳ Adding {len(bots_state['bots_list'])} bots...")
    rights = ChatAdminRights(change_info=True, post_messages=True, edit_messages=True, delete_messages=True,
        ban_users=True, invite_users=True, pin_messages=True, add_admins=False, manage_call=True)
    added = promoted = 0
    total = len(bots_state["bots_list"])
    for i, b_u in enumerate(bots_state["bots_list"], 1):
        try:
            await status.edit(f"⏳ @{b_u} ({i}/{total})")
            be = await client.get_input_entity(b_u)
            if isinstance(full_chat, Channel):
                await client(InviteToChannelRequest(channel=InputPeerChannel(full_chat.id, full_chat.access_hash), users=[be]))
            else: await client(AddChatUserRequest(chat_id=full_chat.id, user_id=be, fwd_limit=0))
            added += 1; await asyncio.sleep(SAFE_ADD_DELAY)
            try:
                if isinstance(full_chat, Channel):
                    await client(EditAdminRequest(channel=full_chat, user_id=be, admin_rights=rights, rank="Admin"))
                else: await client(EditChatAdminRequest(chat_id=full_chat.id, user_id=be, is_admin=True))
                promoted += 1
            except: pass
            await asyncio.sleep(SAFE_PROMOTE_DELAY)
        except: await asyncio.sleep(3)
    await status.edit(f"✅ Added: {added}/{total}\n👑 Promoted: {promoted}/{total}")

@client.on(events.NewMessage(pattern=r'^\.takeadmin$'))
async def takeadmin_cmd(event):
    try: full_chat = await client.get_entity(event.chat_id)
    except Exception as e: return await event.respond(f"❌ {e}")
    status = await event.respond("⏳ Removing...")
    er = ChatAdminRights(); removed = 0
    for i, b_u in enumerate(bots_state["bots_list"], 1):
        try:
            await status.edit(f"⏳ @{b_u} ({i})")
            be = await client.get_entity(b_u)
            if isinstance(full_chat, Channel):
                await client(EditAdminRequest(channel=full_chat, user_id=be, admin_rights=er, rank=""))
            else: await client(EditChatAdminRequest(chat_id=full_chat.id, user_id=be, is_admin=False))
            removed += 1; await asyncio.sleep(SAFE_DEMOTE_DELAY)
        except: await asyncio.sleep(2)
    await status.edit(f"✅ Removed: {removed}")

@client.on(events.NewMessage(pattern=r'^\.giveadmin$'))
async def giveadmin_cmd(event):
    try: full_chat = await client.get_entity(event.chat_id)
    except Exception as e: return await event.respond(f"❌ {e}")
    status = await event.respond("⏳ Promoting...")
    rights = ChatAdminRights(change_info=True, post_messages=True, edit_messages=True, delete_messages=True,
        ban_users=True, invite_users=True, pin_messages=True, add_admins=False, manage_call=True)
    promoted = 0
    for i, b_u in enumerate(bots_state["bots_list"], 1):
        try:
            await status.edit(f"⏳ @{b_u} ({i})")
            be = await client.get_entity(b_u)
            if isinstance(full_chat, Channel):
                await client(EditAdminRequest(channel=full_chat, user_id=be, admin_rights=rights, rank="Admin"))
            else: await client(EditChatAdminRequest(chat_id=full_chat.id, user_id=be, is_admin=True))
            promoted += 1; await asyncio.sleep(SAFE_PROMOTE_DELAY)
        except: await asyncio.sleep(2)
    await status.edit(f"✅ Promoted: {promoted}")

@client.on(events.NewMessage(pattern=r'^\.creategc\s+(\d+)$'))
async def creategc_cmd(event):
    n = int(event.pattern_match.group(1))
    status = await event.respond(f"⏳ Creating {n} GCs...")
    created = 0
    for i in range(n):
        try:
            await status.edit(f"⏳ {i+1}/{n}")
            us = []
            for b in bots_state["bots_list"][:10]:
                try: us.append(await client.get_input_entity(b))
                except: pass
            if us:
                await client(CreateChatRequest(users=us[:10], title=f"Arya GC {i+1}"))
                created += 1; await asyncio.sleep(10)
        except: await asyncio.sleep(8)
    await status.edit(f"✅ Created {created}/{n}")

# ═══════════════════════════════════════════════════════
#   AUTO DELETE / MUTE
# ═══════════════════════════════════════════════════════
@client.on(events.NewMessage(incoming=True))
async def auto_delete_handler(event):
    cid = event.chat_id
    if not state.auto_delete_chats.get(cid, False): return
    if not event.sender_id: return
    uid = event.sender_id; un = None
    try:
        s = await event.get_sender(); un = getattr(s, 'username', None)
    except: pass
    if cid in state.delete_target_users and state.delete_target_users[cid]:
        if state.should_delete_user(cid, uid, un):
            try: await event.delete()
            except: pass
        return
    if not state.is_user_safe(uid, un):
        try: await event.delete()
        except: pass

@client.on(events.NewMessage(pattern=r'^\.muteall$'))
async def muteall_cmd(event):
    state.auto_delete_chats[event.chat_id] = True; state.save_auto_delete()
    await event.respond("🗑️ MUTE ALL ON")

@client.on(events.NewMessage(pattern=r'^\.unmuteall$'))
async def unmuteall_cmd(event):
    if event.chat_id in state.auto_delete_chats:
        state.auto_delete_chats[event.chat_id] = False; state.save_auto_delete()
    await event.respond("✅ OFF")

@client.on(events.NewMessage(pattern=r'^\.mute$'))
async def mute_user_cmd(event):
    if event.is_reply:
        r = await event.get_reply_message(); un = None
        try:
            s = await r.get_sender(); un = getattr(s, 'username', None)
        except: pass
        state.add_delete_target(event.chat_id, r.sender_id, un)
        if not state.auto_delete_chats.get(event.chat_id, False):
            state.auto_delete_chats[event.chat_id] = True; state.save_auto_delete()
        await event.respond("🤐 MUTED")
    else: await event.respond("Reply with `.mute`")

@client.on(events.NewMessage(pattern=r'^\.unmute$'))
async def unmute_user_cmd(event):
    if event.is_reply:
        r = await event.get_reply_message()
        state.delete_target_users.get(event.chat_id, set()).discard(r.sender_id)
        state.save_delete_targets(); await event.respond("🗣️ UNMUTED")
    else: await event.respond("Reply with `.unmute`")

# ═══════════════════════════════════════════════════════
#   PROFILE COPY
# ═══════════════════════════════════════════════════════
@client.on(events.NewMessage(pattern=r'^\.copy$'))
async def copy_profile_cmd(event):
    if not event.is_reply: return await event.respond("Reply with `.copy`")
    try:
        if state.original_name is None:
            me = await client.get_me(); state.original_name = me.first_name
            photos = await client.get_profile_photos('me', limit=1)
            if photos: state.original_photo = photos[0]
        r = await event.get_reply_message(); u = await r.get_sender()
        await client(functions.account.UpdateProfileRequest(first_name=u.first_name or "User"))
        photos = await client.get_profile_photos(u.id, limit=1)
        if photos:
            path = os.path.join(str(MEDIA_CACHE_DIR), f"profile_{u.id}.jpg")
            await client.download_media(photos[0], file=path)
            uploaded = await client.upload_file(path)
            await client(functions.photos.UploadProfilePhotoRequest(file=uploaded))
            _cleanup_later(path, 30)
        await event.respond("✅ Copied! `.normal` to restore")
    except Exception as e: await event.respond(f"❌ {str(e)[:100]}")

@client.on(events.NewMessage(pattern=r'^\.normal$'))
async def normal_profile_cmd(event):
    try:
        if state.original_name is None: return await event.respond("No original")
        await client(functions.account.UpdateProfileRequest(first_name=state.original_name))
        if state.original_photo:
            photos = await client.get_profile_photos('me')
            if photos:
                await client(functions.photos.DeletePhotosRequest(
                    id=[p for p in photos if p.id != state.original_photo.id]))
        await event.respond("✅ Restored")
    except Exception as e: await event.respond(f"❌ {str(e)[:100]}")

# ═══════════════════════════════════════════════════════
#   MEDIA
# ═══════════════════════════════════════════════════════
@client.on(events.NewMessage(pattern=r'^\.yt\s+(.+)'))
async def yt_download_cmd(event):
    query = event.pattern_match.group(1).strip()
    status = await event.reply(f"🎬 Searching: `{query}`...")
    try:
        import yt_dlp
        opts = {'format': 'best[ext=mp4][height<=720]/best[ext=mp4]/best',
                'outtmpl': os.path.join(str(MEDIA_CACHE_DIR), 'yt_%(id)s.%(ext)s'), 'quiet': True,
                'default_search': 'ytsearch1', 'noplaylist': True,
                'extractor_args': {'youtube': {'player_client': ['android', 'web']}}}
        def _dl():
            with yt_dlp.YoutubeDL(opts) as ydl:
                return ydl.extract_info(f"ytsearch1:{query}", download=True)
        info = await asyncio.get_event_loop().run_in_executor(None, _dl)
        if info.get('entries'): info = info['entries'][0]
        vid = info.get('id', 'x'); files = glob.glob(os.path.join(str(MEDIA_CACHE_DIR), f"yt_{vid}.*"))
        if not files: return await status.edit("❌ Download fail")
        fp = files[0]
        if os.path.getsize(fp) > 200*1024*1024:
            _cleanup_later(fp, 5); return await status.edit("❌ Too large")
        await event.reply(file=fp, caption=f"🎬 **{info.get('title', query)}**\n👤 {await _sender_name(event)}",
                          supports_streaming=True)
        await status.delete()
        _cleanup_later(fp, 60)
    except ImportError: await status.edit("❌ `pip install yt-dlp`")
    except Exception as e: await status.edit(f"⚠️ {str(e)[:180]}")

@client.on(events.NewMessage(pattern=r'^\.song\s+(.+)'))
async def song_download_cmd(event):
    query = event.pattern_match.group(1).strip()
    status = await event.reply(f"🔎 Searching: `{query}`...")
    try:
        import yt_dlp
        opts = {'format': 'bestaudio[ext=m4a]/bestaudio/best',
                'outtmpl': os.path.join(str(MEDIA_CACHE_DIR), 'song_%(id)s.%(ext)s'), 'quiet': True,
                'default_search': 'ytsearch1', 'noplaylist': True,
                'extractor_args': {'youtube': {'player_client': ['android', 'web']}}}
        def _dl():
            with yt_dlp.YoutubeDL(opts) as ydl:
                return ydl.extract_info(f"ytsearch1:{query}", download=True)
        info = await asyncio.get_event_loop().run_in_executor(None, _dl)
        if info.get('entries'): info = info['entries'][0]
        vid = info.get('id', 'x'); files = glob.glob(os.path.join(str(MEDIA_CACHE_DIR), f"song_{vid}.*"))
        if not files: return await status.edit("❌ Download fail")
        await event.reply(file=files[0], caption=f"🎵 **{info.get('title', query)}**\n👤 {await _sender_name(event)}",
                          attributes=[DocumentAttributeFilename(file_name=f"{info.get('title', query)[:60]}.m4a")])
        await status.delete()
        _cleanup_later(files[0], 60)
    except ImportError: await status.edit("❌ `pip install yt-dlp`")
    except Exception as e: await status.edit(f"⚠️ {str(e)[:180]}")

@client.on(events.NewMessage(pattern=r'^\.music\s+(.+)'))
async def music_cmd(event): await song_download_cmd(event)

@client.on(events.NewMessage(pattern=r'^\.logo(?:\s+(.+))?$'))
async def logo_cmd(event):
    if not PIL_AVAILABLE: return await event.reply("❌ `pip install pillow`")
    args = (event.pattern_match.group(1) or "").strip().split()
    if not args: return await event.reply("❌ `.logo <name> boy/girl [age]`")
    gender, age = "boy", 0
    if args and args[-1].isdigit():
        a = int(args[-1])
        if 1 <= a <= 120: age = a; args = args[:-1]
    if args and args[-1].lower() in ("boy","girl","b","g","male","female","m","f"):
        g = args[-1].lower(); gender = "boy" if g in ("boy","b","male","m") else "girl"
        args = args[:-1]
    name = " ".join(args).strip()
    if not name: return await event.reply("❌ Name missing!")
    status = await event.reply(f"🎨 **LOGO**\n📥 {gender} fetch...\n✍️ `{name}`")
    load_all_fonts()
    out = os.path.join(str(MEDIA_CACHE_DIR), f"logo_{int(time.time())}.jpg")
    try:
        loop = asyncio.get_event_loop()
        await status.edit("🔍 Search...")
        url, data = await loop.run_in_executor(None, fetch_random_image, gender, age)
        await status.edit(f"✍️ `{name}` writing...")
        await loop.run_in_executor(None, create_logo, data, name, out, 0.65)
        cap = f"⚡ **ARYA LOGO** ⚡\n\n🔮 **Name:** `{name}`\n🎭 {gender.title()}\n"
        if age: cap += f"🎂 Age: {age}\n"
        cap += f"👤 **By:** {await _sender_name(event)}"
        await event.reply(file=out, caption=cap); await status.delete()
        _cleanup_later(out, 30)
    except Exception as e: await status.edit(f"⚠️ `{str(e)[:180]}`")

@client.on(events.NewMessage(pattern=r'^\.fem\s+(.+)'))
async def fem_cmd(event):
    if not PIL_AVAILABLE: return await event.reply("❌ `pip install pillow`")
    full = event.pattern_match.group(1).strip()
    if "|" in full: term, wname = [x.strip() for x in full.split("|", 1)]
    else: term = wname = full
    if not term: return await event.reply("❌ Search missing!")
    status = await event.reply(f"🐾 **FAMOUS**\n🔍 `{term}`\n✍️ `{wname}`")
    load_all_fonts()
    out = os.path.join(str(MEDIA_CACHE_DIR), f"fem_{int(time.time())}.jpg")
    try:
        loop = asyncio.get_event_loop()
        await status.edit(f"🔍 '{term}' search...")
        url, data = await loop.run_in_executor(None, fetch_famous_image, term)
        await status.edit(f"✍️ Writing...")
        await loop.run_in_executor(None, create_logo, data, wname, out, 0.60)
        await event.reply(file=out, caption=f"🐾 **FAMOUS** 🐾\n\n🔍 `{term.title()}`\n✍️ `{wname.title()}`\n👤 {await _sender_name(event)}")
        await status.delete()
        _cleanup_later(out, 30)
    except Exception as e: await status.edit(f"⚠️ `{str(e)[:180]}`")

@client.on(events.NewMessage(pattern=r'^\.(?:custmstk|cs)\s+(.+)'))
async def custmstk_cmd(event):
    if not event.is_reply: return await event.reply("❌ Reply to a sticker")
    reply = await event.get_reply_message()
    if not reply or not reply.document or not reply.sticker:
        return await event.reply("❌ Reply must be sticker")
    if not PIL_AVAILABLE: return await event.reply("❌ `pip install pillow`")
    naam = event.pattern_match.group(1).strip()[:40]
    if not naam: return await event.reply("❌ Name missing!")
    mime = reply.document.mime_type or ""
    is_video = mime == "video/webm"; is_tgs = mime == "application/x-tgsticker"; is_static = mime == "image/webp"
    if not (is_video or is_tgs or is_static): return await event.reply(f"❌ Unknown type: `{mime}`")
    kind = "video" if is_video else ("Lottie" if is_tgs else "static")
    status = await event.reply(f"🎨 **{kind} sticker** → `{naam}`\n⏳ 5-40 sec")
    tmp = None
    try:
        tmp = await reply.download_media(file=MEDIA_CACHE_DIR)
        with open(tmp, "rb") as f: data = f.read()
        loop = asyncio.get_event_loop(); load_all_fonts()
        if is_video or is_tgs:
            fn = _sticker_video if is_video else _sticker_tgs
            out = await loop.run_in_executor(None, fn, data, naam)
            await client.send_file(event.chat_id, file=out, force_document=False,
                mime_type="video/webm",
                attributes=[DocumentAttributeSticker(alt="", stickerset=InputStickerSetEmpty()),
                            DocumentAttributeVideo(duration=3, w=512, h=512, nosound=True)],
                reply_to=event.reply_to_msg_id)
        else:
            out = await loop.run_in_executor(None, _sticker_static, data, naam)
            await client.send_file(event.chat_id, file=out, force_document=False,
                mime_type="image/webp",
                attributes=[DocumentAttributeSticker(alt="", stickerset=InputStickerSetEmpty()),
                            DocumentAttributeImageSize(w=512, h=512)],
                reply_to=event.reply_to_msg_id)
        await status.delete()
    except Exception as e: await status.edit(f"❌ `{str(e)[:200]}`")
    finally:
        if tmp and os.path.exists(tmp):
            _cleanup_later(tmp, 5)
            # ═══════════════════════════════════════════════════════
#   ARYA USERBOT v11.3 — PART 2
#   File: Arya_part2.py
# ═══════════════════════════════════════════════════════

# ═══════════════════════════════════════════════════════
#   FUN
# ═══════════════════════════════════════════════════════
@client.on(events.NewMessage(pattern=r'^\.roast(?:\s+(.+))?$'))
async def roast_cmd(event):
    args = (event.pattern_match.group(1) or "").strip().split()
    target = await _resolve_target_tele(event, args) or await _sender_name(event)
    await event.reply(f"🔥 **{target}**\n\n{random.choice(ROASTS)}")

@client.on(events.NewMessage(pattern=r'^\.shayari$'))
async def shayari_cmd(event):
    target = await _resolve_target_tele(event, None) if event.is_reply else None
    name = await _sender_name(event); sh = random.choice(SHAYARI)
    if target: await event.reply(f"🌹 **For {target}**\n\n{sh}\n\n— **{name}** 💌")
    else: await event.reply(f"🌹 **Shayari**\n\n{sh}\n\n— **{name}**")

@client.on(events.NewMessage(pattern=r'^\.joke$'))
async def joke_cmd(event):
    target = await _resolve_target_tele(event, None) if event.is_reply else None
    j = random.choice(JOKES); name = await _sender_name(event)
    if target: await event.reply(f"😂 **For {target}**\n\n{j}\n\n— **{name}**")
    else: await event.reply(f"😂 **Joke**\n\n{j}\n\n— **{name}**")

@client.on(events.NewMessage(pattern=r'^\.quote$'))
async def quote_cmd(event):
    q = random.choice(QUOTES); name = await _sender_name(event)
    target = await _resolve_target_tele(event, None) if event.is_reply else None
    if target: await event.reply(f"💡 **For {target}**\n\n{q}\n\n— **{name}**")
    else: await event.reply(f"💡 **Quote**\n\n{q}\n\n— **{name}**")

@client.on(events.NewMessage(pattern=r'^\.qt$'))
async def qt_cmd(event):
    s = random.choice(FLIRT_SHAYARI); name = await _sender_name(event)
    target = await _resolve_target_tele(event, None) if event.is_reply else None
    if target: await event.reply(f"💕 **For {target}**\n\n{s}\n\n— **{name}** 😘")
    else: await event.reply(f"💕 **Flirt**\n\n{s}\n\n— **{name}**")

@client.on(events.NewMessage(pattern=r'^\.truth$'))
async def truth_cmd(event): await event.reply(f"💭 **TRUTH**\n\n{random.choice(TRUTHS)}")

@client.on(events.NewMessage(pattern=r'^\.dare$'))
async def dare_cmd(event): await event.reply(f"🎯 **DARE**\n\n{random.choice(DARES)}")

@client.on(events.NewMessage(pattern=r'^\.(?:ship|love)(?:\s+(.+))?$'))
async def ship_cmd(event):
    args = (event.pattern_match.group(1) or "").strip().split()
    if event.is_reply and len(args) == 0:
        r = await event.get_reply_message()
        try:
            u = await r.get_sender(); n2 = u.first_name or "User"
        except: n2 = "Unknown"
        n1 = await _sender_name(event)
    elif len(args) >= 2: n1, n2 = args[0], args[1]
    else: return await event.reply("❌ `.ship n1 n2` or reply")
    seed = sum(ord(c) for c in (n1+n2).lower()); pct = (seed * 7) % 101
    bar = "❤️" * (pct // 10) + "🖤" * (10 - pct // 10)
    if pct >= 90: msg = "🔥 PERFECT! 💍"
    elif pct >= 70: msg = "😍 Achi jodi!"
    elif pct >= 50: msg = "🙂 Theek hai"
    elif pct >= 30: msg = "😐 Hope mat"
    else: msg = "💔 Bhool jao"
    await event.reply(f"💘 **LOVE** 💘\n\n👤 {n1}\n👤 {n2}\n\n💗 `{pct}%`\n{bar}\n\n{msg}")

@client.on(events.NewMessage(pattern=r'^\.(?:coin|flip)$'))
async def coin_cmd(event): await event.reply(f"🪙 **{random.choice(['HEADS','TAILS'])}**")

@client.on(events.NewMessage(pattern=r'^\.(?:dice|roll)(?:\s+(\d+))?$'))
async def dice_cmd(event):
    n = 6
    if event.pattern_match.group(1):
        try: n = max(2, min(int(event.pattern_match.group(1)), 1000))
        except: n = 6
    await event.reply(f"🎲 **{random.randint(1, n)}** (1-{n})")

@client.on(events.NewMessage(pattern=r'^\.8ball\s+(.+)'))
async def eightball_cmd(event):
    q = event.pattern_match.group(1).strip()
    ans = ["✅ Bilkul haan!", "❌ Nahi bhai", "🤔 Shayad", "💯 Pakka",
           "🚫 Kabhi nahi", "🎯 Try kar", "😏 Zaroorat nahi", "🌧️ Baad me",
           "🔥 Mehnat kar", "🤷 Kaun jaane?"]
    await event.reply(f"🎱 **Q:** {q}\n\n**A:** {random.choice(ans)}")

@client.on(events.NewMessage(pattern=r'^\.rps\s+(\S+)'))
async def rps_cmd(event):
    user = event.pattern_match.group(1).lower().replace("scissors", "scissor")
    if user not in ("rock", "paper", "scissor"): return await event.reply("❌ `.rps rock/paper/scissor`")
    bot = random.choice(["rock", "paper", "scissor"])
    emoji = {"rock":"🪨","paper":"📄","scissor":"✂️"}
    if user == bot: res = "🤝 TIE!"
    elif (user=="rock" and bot=="scissor") or (user=="paper" and bot=="rock") or (user=="scissor" and bot=="paper"):
        res = "🎉 YOU WIN!"
    else: res = "😎 BOT WINS!"
    await event.reply(f"🎮 **RPS**\n\n👤 {emoji[user]} {user.title()}\n🤖 {emoji[bot]} {bot.title()}\n\n**{res}**")

@client.on(events.NewMessage(pattern=r'^\.cat$'))
async def cat_cmd(event):
    try:
        r = requests.get("https://api.thecatapi.com/v1/images/search", headers=IMG_HEADERS, timeout=15).json()
        await event.reply(file=r[0]['url'], caption="🐱 Meow!")
    except Exception as e: await event.reply(f"❌ {str(e)[:100]}")

@client.on(events.NewMessage(pattern=r'^\.dog$'))
async def dog_cmd(event):
    try:
        r = requests.get("https://dog.ceo/api/breeds/image/random", headers=IMG_HEADERS, timeout=15).json()
        await event.reply(file=r['message'], caption="🐶 Woof!")
    except Exception as e: await event.reply(f"❌ {str(e)[:100]}")

def _apply_wasted(img_bytes):
    img = Image.open(BytesIO(img_bytes)).convert("RGB")
    W, H = img.size
    img = ImageEnhance.Color(img).enhance(0.3)
    img = ImageEnhance.Brightness(img).enhance(0.7)
    draw = ImageDraw.Draw(img, "RGBA")
    font = _get_font(int(W * 0.18)); text = "WASTED"
    bb = draw.textbbox((0, 0), text, font=font, stroke_width=6)
    tw, th = bb[2]-bb[0], bb[3]-bb[1]
    x, y = (W-tw)//2 - bb[0], (H-th)//2 - bb[1]
    draw.text((x+5, y+5), text, font=font, fill=(0,0,0,220))
    draw.text((x, y), text, font=font, fill=(255,30,30,255), stroke_width=6, stroke_fill=(0,0,0))
    out = BytesIO(); img.save(out, "JPEG", quality=92); out.seek(0)
    return out

@client.on(events.NewMessage(pattern=r'^\.wasted$'))
async def wasted_cmd(event):
    if not PIL_AVAILABLE: return await event.reply("❌ `pip install pillow`")
    data = None; src = ""
    if event.is_reply:
        r = await event.get_reply_message()
        if r.photo:
            tmp = await r.download_media(file=MEDIA_CACHE_DIR)
            with open(tmp, "rb") as f: data = f.read()
            _cleanup_later(tmp, 5)
            src = "reply"
    if not data:
        try:
            photos = await client.get_profile_photos('me', limit=1)
            if photos:
                tmp = await client.download_media(photos[0], file=MEDIA_CACHE_DIR)
                with open(tmp, "rb") as f: data = f.read()
                _cleanup_later(tmp, 5)
                src = "profile"
        except: pass
    if not data: return await event.reply("❌ Reply photo or set profile!")
    status = await event.reply(f"💀 Wasting ({src})...")
    load_all_fonts()
    try:
        out = await asyncio.get_event_loop().run_in_executor(None, _apply_wasted, data)
        await event.reply(file=out, caption="💀 **WASTED**"); await status.delete()
    except Exception as e: await status.edit(f"❌ {str(e)[:180]}")

# ═══════════════════════════════════════════════════════
#   AFK
# ═══════════════════════════════════════════════════════
def save_afk_data():
    try:
        with open(AFK_USERS_FILE, 'w') as f:
            json.dump({str(k): {'reason': v['reason'], 'time': v['time']} for k, v in afk_users.items()}, f)
        with open(AFK_STATS_FILE, 'w') as f:
            json.dump({str(k): v for k, v in afk_stats.items()}, f)
    except: pass

@client.on(events.NewMessage(pattern=r'^\.afk(?:\s+(.*))?$'))
async def afk_handler(event):
    uid = event.sender_id
    if uid in afk_users: return await event.reply("Already AFK!")
    reason = event.pattern_match.group(1) or "Away"
    afk_users[uid] = {'reason': reason, 'time': time.time()}
    afk_stats.setdefault(uid, {'total': 0, 'duration': 0})['total'] += 1
    save_afk_data(); await event.reply(f"🫡 AFK: {reason}")

@client.on(events.NewMessage(pattern=r'^\.unafk$'))
async def unafk_handler(event):
    uid = event.sender_id
    if uid not in afk_users: return await event.reply("Not AFK!")
    d = int(time.time() - afk_users[uid]['time'])
    afk_stats[uid]['duration'] += d; del afk_users[uid]; save_afk_data()
    await event.reply(f"🫡 Back! {readable_time(d)}")

@client.on(events.NewMessage(pattern=r'^\.afkstats$'))
async def afkstats_handler(event):
    uid = event.sender_id
    if uid not in afk_stats: return await event.reply("No stats")
    s = afk_stats[uid]
    await event.reply(f"📊 Total: {s['total']}\n⏱️ {readable_time(s['duration'])}")

@client.on(events.NewMessage(pattern=r'^\.afkquote$'))
async def afkquote_handler(event): await event.reply(f"💭 {random.choice(AFK_QUOTES)}")

# ═══════════════════════════════════════════════════════
#   RAID
# ═══════════════════════════════════════════════════════
async def get_target_user(event, target_input):
    try:
        if target_input and target_input.isdigit():
            try: return await client.get_entity(int(target_input))
            except: pass
        if target_input:
            t = target_input.lstrip('@')
            try: return await client.get_entity(t)
            except: pass
        if event.is_reply:
            r = await event.get_reply_message(); return await r.get_sender()
    except: pass
    return None

@client.on(events.NewMessage(pattern=r"^\.replyraid\s+(\w+)(?:\s+(.+))?$"))
async def activate_reply_raid(event):
    rt = event.pattern_match.group(1).lower()
    ti = event.pattern_match.group(2) if event.pattern_match.group(2) else None
    if rt not in ["hindi", "english", "flirthin", "flirteng"]:
        return await event.reply("Types: hindi, english, flirthin, flirteng")
    target_user = await get_target_user(event, ti) if ti else (await get_target_user(event, None) if event.is_reply else None)
    if not target_user: return await event.reply("Reply or username/id")
    if is_owner(target_user.id): return await event.reply("Cannot raid owner")
    if target_user.id in active_raids["users"]: return await event.reply("Already")
    active_raids["users"][target_user.id] = True
    active_raids["stats"][target_user.id] = 0
    active_raids["start_time"][target_user.id] = time.time()
    active_raids["raid_type"][target_user.id] = rt
    await event.reply(f"🎭 ON\n🎯 {utils.get_display_name(target_user)}\n🗣️ {rt.upper()}")

@client.on(events.NewMessage())
async def handle_reply_raid(event):
    if event.sender_id in active_raids["users"]:
        try:
            rt = active_raids["raid_type"].get(event.sender_id, "english")
            if rt == "hindi": template = random.choice(HINDI_RAID_LIST1 + HINDI_RAID_LIST3)
            elif rt == "english": template = ENGLISH_RAID[0]
            elif rt == "flirthin": template = FLIRTHIN_RAID[0]
            else: template = FLIRTENG_RAID[0]
            emoji = next(ROTATING_EMOJIS)
            msg = template.format(emoji=emoji) if "{emoji}" in template else template
            try: await event.reply(f"[User](tg://user?id={event.sender_id}) {msg}")
            except: await client.send_message(event.chat_id, f"[User](tg://user?id={event.sender_id}) {msg}")
            active_raids["stats"][event.sender_id] += 1
            await asyncio.sleep(RAID_DELAY if RAID_DELAY > 0 else 2)
        except FloodWaitError as e: await asyncio.sleep(e.seconds + 1)
        except: pass

@client.on(events.NewMessage(pattern=r"^\.stopraid$"))
async def stop_all_raids(event):
    if not active_raids["users"]: return await event.reply("No raids")
    n = len(active_raids["users"])
    for k in ["users", "stats", "start_time", "raid_type"]: active_raids[k].clear()
    await event.reply(f"✅ Stopped {n}")

@client.on(events.NewMessage(pattern=r"^\.dreplyraid(?:\s+(.+))?$"))
async def deactivate_raid(event):
    ti = event.pattern_match.group(1); uid = None
    if ti:
        tu = await get_target_user(event, ti)
        if tu: uid = tu.id
    elif event.is_reply:
        r = await event.get_reply_message(); uid = r.sender_id
    if not uid: return await event.reply("Provide target")
    if uid in active_raids["users"]:
        hits = active_raids["stats"][uid]
        for k in ["users", "stats", "start_time", "raid_type"]: active_raids[k].pop(uid, None)
        await event.reply(f"✅ STOPPED ({hits} msgs)")
    else: await event.reply("No raid")

@client.on(events.NewMessage(pattern=r"^\.raidinfo$"))
async def raid_info(event):
    if not active_raids["users"]: return await event.reply("No raids")
    info = "🎭 RAIDS\n"
    for uid in active_raids["users"]:
        try:
            u = await client.get_entity(uid); d = time.time() - active_raids["start_time"][uid]
            info += f"🎯 {utils.get_display_name(u)} — {active_raids['stats'][uid]} msgs / {int(d)}s\n"
        except: info += f"🎯 {uid}\n"
    await event.reply(info)

# ═══════════════════════════════════════════════════════
#   EXTENDED ADMINS
# ═══════════════════════════════════════════════════════
@client.on(events.NewMessage(pattern=r'^\.admins$'))
async def ext_admins_cmd(event):
    if not is_owner(event.sender_id): return await event.reply("❌ Owner only")
    al = "\n".join(f"• `{a}`" for a in sorted(ext_admins)) if ext_admins else "⚠️ None"
    await event.reply(f"👑 Owner: `{OWNER_ID}`\nSudo: `{len(sudo_users)}`\nExtra: `{len(ext_admins)}`\n\n{al}")

@client.on(events.NewMessage(pattern=r'^\.addadmin(?:\s|$)'))
async def ext_addadmin_cmd(event):
    if not is_owner(event.sender_id): return await event.reply("❌ Owner only")
    targets = []
    if event.is_reply:
        r = await event.get_reply_message(); targets.append(r.sender_id)
    else:
        for a in event.text.strip().split()[1:]:
            try: u = await client.get_entity(a); targets.append(u.id)
            except: pass
    added = []
    for uid in targets:
        if not is_owner(uid) and uid not in ext_admins:
            ext_admins.add(uid); added.append(str(uid))
    save_ext_admins()
    await event.reply(f"✅ Added: `{', '.join(added)}`" if added else "⚠️ Already")

@client.on(events.NewMessage(pattern=r'^\.deladmin(?:\s|$)'))
async def ext_deladmin_cmd(event):
    if not is_owner(event.sender_id): return await event.reply("❌ Owner only")
    targets = []
    if event.is_reply:
        r = await event.get_reply_message(); targets.append(r.sender_id)
    else:
        for a in event.text.strip().split()[1:]:
            try: u = await client.get_entity(a); targets.append(u.id)
            except: pass
    removed = []
    for uid in targets:
        if uid in ext_admins: ext_admins.discard(uid); removed.append(str(uid))
    save_ext_admins()
    await event.reply(f"🗑️ {', '.join(removed)}" if removed else "⚠️ None")

# ═══════════════════════════════════════════════════════
#   GOD RAID / REPLY ARYA
# ═══════════════════════════════════════════════════════
@client.on(events.NewMessage(pattern=r'^\.replygod(?:\s|$)'))
async def ext_replygod_cmd(event):
    targets = []
    if event.is_reply:
        r = await event.get_reply_message(); targets.append(r.sender_id)
    else:
        for a in event.text.strip().split()[1:]:
            try: u = await client.get_entity(a); targets.append(u.id)
            except: pass
    if not targets: return await event.reply("❌ Reply/@user")
    added = []
    for uid in targets:
        if not is_owner(uid): replygod_users.add(uid); added.append(str(uid))
    await event.reply(f"💥 ON → `{', '.join(added)}`\n🛑 .sgod")

@client.on(events.NewMessage(pattern=r'^\.sgod(?:\s|$)'))
async def ext_sgod_cmd(event):
    if event.is_reply:
        r = await event.get_reply_message(); replygod_users.discard(r.sender_id)
        return await event.reply("🛑 Removed")
    replygod_users.clear(); await event.reply("🛑 ALL OFF")

@client.on(events.NewMessage(pattern=r'^\.replyarya\s+(.+)'))
async def ext_replyarya_cmd(event):
    if not event.is_reply: return await event.reply("❌ Reply + `.replyarya <text> <count>`")
    arg = event.pattern_match.group(1).strip()
    parts = arg.rsplit(None, 1)
    if len(parts) < 2 or not parts[1].isdigit(): return await event.reply("❌ `.replyarya <text> <count>`")
    text = parts[0]; count = max(1, min(int(parts[1]), 100))
    r = await event.get_reply_message(); uid = r.sender_id
    if is_owner(uid): return await event.reply("❌ Owner")
    replyarya_users[uid] = {"text": text, "count": count}
    await event.reply(f"☄️ ON → `{uid}` × `{count}`\n🛑 .smarya")

@client.on(events.NewMessage(pattern=r'^\.smarya(?:\s|$)'))
async def ext_smarya_cmd(event):
    if event.is_reply:
        r = await event.get_reply_message(); replyarya_users.pop(r.sender_id, None)
        return await event.reply("🛑 Removed")
    replyarya_users.clear(); await event.reply("🛑 ALL OFF")

# ═══════════════════════════════════════════════════════
#   SPAM
# ═══════════════════════════════════════════════════════
async def _spray_loop(chat, get_text):
    try:
        while chat in spray_tasks:
            txt = get_text()
            if txt is None: break
            try: await client.send_message(chat, txt)
            except FloodWaitError as fw: await asyncio.sleep(fw.seconds)
            except RPCError: spray_tasks.pop(chat, None); break
            except: await asyncio.sleep(2)
            await asyncio.sleep(SPRAY_DELAY)
    except asyncio.CancelledError: pass
    finally: spray_tasks.pop(chat, None)

@client.on(events.NewMessage(pattern=r'^\.spray\s+(.+)'))
async def ext_spray_cmd(event):
    text = event.pattern_match.group(1)[:4000]; chat = event.chat_id
    if chat in spray_tasks and not spray_tasks[chat].done(): return await event.reply("⚠️ Active!")
    spray_tasks[chat] = asyncio.create_task(_spray_loop(chat, lambda: text))
    await event.reply("💣 Started\n🛑 .dspray")

@client.on(events.NewMessage(pattern=r'^\.dspray$'))
async def ext_dspray_cmd(event):
    chat = event.chat_id
    if chat not in spray_tasks: return await event.reply("⚠️ No active")
    try: spray_tasks[chat].cancel()
    except: pass
    spray_tasks.pop(chat, None); await event.reply("🛑 Stopped")

@client.on(events.NewMessage(pattern=r'^\.tspray\s+(\d+)$'))
async def ext_tspray_cmd(event):
    idx = int(event.pattern_match.group(1)) - 1
    if idx < 0 or idx >= len(ext_spam_texts): return await event.reply(f"❌ Total {len(ext_spam_texts)}")
    text = ext_spam_texts[idx]; chat = event.chat_id
    if chat in spray_tasks and not spray_tasks[chat].done(): return await event.reply("⚠️ Active!")
    spray_tasks[chat] = asyncio.create_task(_spray_loop(chat, lambda: text))
    await event.reply(f"💣 TSpray [{idx+1}]")

@client.on(events.NewMessage(pattern=r'^\.rspray$'))
async def ext_rspray_cmd(event):
    if not ext_spam_texts: return await event.reply("📭 No texts")
    chat = event.chat_id
    if chat in spray_tasks and not spray_tasks[chat].done(): return await event.reply("⚠️ Active!")
    spray_tasks[chat] = asyncio.create_task(_spray_loop(chat, lambda: random.choice(ext_spam_texts)))
    await event.reply(f"🎲 RSpray ({len(ext_spam_texts)})")

@client.on(events.NewMessage(pattern=r'^\.multispray$'))
async def ext_multispray_cmd(event):
    if not ext_spam_texts: return await event.reply("📭 No texts")
    chat = event.chat_id
    if chat in spray_tasks and not spray_tasks[chat].done(): return await event.reply("⚠️ Active!")
    counter = {'i': 0}
    def nxt():
        t = ext_spam_texts[counter['i'] % len(ext_spam_texts)]; counter['i'] += 1
        return t
    spray_tasks[chat] = asyncio.create_task(_spray_loop(chat, nxt))
    await event.reply("🔄 MultiSpray")

@client.on(events.NewMessage(pattern=r'^\.countspray\s+(\d+)\s+(.+)'))
async def ext_countspray_cmd(event):
    count = int(event.pattern_match.group(1)); text = event.pattern_match.group(2)[:4000]
    if count < 1 or count > 500: return await event.reply("❌ 1-500")
    chat = event.chat_id
    if chat in spray_tasks and not spray_tasks[chat].done(): return await event.reply("⚠️ Active!")
    counter = {'n': 0}
    def nxt():
        if counter['n'] >= count: return None
        counter['n'] += 1
        return text
    spray_tasks[chat] = asyncio.create_task(_spray_loop(chat, nxt))
    await event.reply(f"🎯 CountSpray {count}")

@client.on(events.NewMessage(pattern=r'^\.spraydelay\s+([\d.]+)$'))
async def ext_spraydelay_cmd(event):
    global SPRAY_DELAY
    try: val = float(event.pattern_match.group(1))
    except: return await event.reply("❌ Invalid")
    val = max(0.1, min(val, 60)); old = SPRAY_DELAY; SPRAY_DELAY = val
    await event.reply(f"⚡ `{old}s` → `{val}s`")

# ═══════════════════════════════════════════════════════
#   TEXT MANAGER
# ═══════════════════════════════════════════════════════
@client.on(events.NewMessage(pattern=r'^\.addtext\s+(.+)'))
async def ext_addtext_cmd(event):
    ext_spam_texts.append(event.pattern_match.group(1).strip()[:4000]); save_ext_spam_texts()
    await event.reply(f"✅ Slot {len(ext_spam_texts)}")

@client.on(events.NewMessage(pattern=r'^\.listtexts$'))
async def ext_listtexts_cmd(event):
    if not ext_spam_texts: return await event.reply("📭 Empty")
    lines = [f"📋 Texts ({len(ext_spam_texts)})"]
    for i, t in enumerate(ext_spam_texts, 1): lines.append(f"**{i}.** `{t[:50]}`")
    await event.reply("\n".join(lines))

@client.on(events.NewMessage(pattern=r'^\.deltext\s+(\d+)$'))
async def ext_deltext_cmd(event):
    idx = int(event.pattern_match.group(1)) - 1
    if idx < 0 or idx >= len(ext_spam_texts): return await event.reply("❌ Invalid")
    ext_spam_texts.pop(idx); save_ext_spam_texts(); await event.reply("🗑️ Deleted")

@client.on(events.NewMessage(pattern=r'^\.edittext\s+(\d+)\s+(.+)'))
async def ext_edittext_cmd(event):
    idx = int(event.pattern_match.group(1)) - 1
    if idx < 0 or idx >= len(ext_spam_texts): return await event.reply("❌ Invalid")
    ext_spam_texts[idx] = event.pattern_match.group(2)[:4000]; save_ext_spam_texts()
    await event.reply(f"✏️ Updated {idx+1}")

@client.on(events.NewMessage(pattern=r'^\.cleartext confirm$'))
async def ext_cleartext_cmd(event):
    n = len(ext_spam_texts); ext_spam_texts.clear(); save_ext_spam_texts()
    await event.reply(f"🗑️ Cleared {n}")

# ═══════════════════════════════════════════════════════
#   WATCHSPAM
# ═══════════════════════════════════════════════════════
@client.on(events.NewMessage(pattern=r'^\.watchspam\s+(\S+)(?:\s+(\d+))?(?:\s+([\d.]+))?$'))
async def ext_watchspam_cmd(event):
    target = event.pattern_match.group(1).lstrip("@")
    limit = int(event.pattern_match.group(2)) if event.pattern_match.group(2) else 3
    sec = float(event.pattern_match.group(3)) if event.pattern_match.group(3) else 5.0
    limit = max(1, min(limit, 20)); sec = max(1.0, min(sec, 60.0))
    try:
        u = await client.get_entity(target); uid = u.id; un = getattr(u, "first_name", target) or target
    except: return await event.reply("❌ Not found")
    watch_spam[(event.chat_id, uid)] = {"limit": limit, "seconds": sec, "times": [], "name": un}
    await event.reply(f"👁️ ON: `{un}` ({limit}/{sec}s)")

@client.on(events.NewMessage(pattern=r'^\.unwatchspam(?:\s|$)'))
async def ext_unwatchspam_cmd(event):
    chat = event.chat_id; args = event.text.strip().split()[1:]
    removed = []
    if args:
        for a in args:
            try:
                u = await client.get_entity(a.lstrip("@"))
                k = (chat, u.id)
                if k in watch_spam: removed.append(watch_spam[k]["name"]); del watch_spam[k]
            except: pass
    else:
        for k in [k for k in watch_spam if k[0] == chat]:
            removed.append(watch_spam[k]["name"]); del watch_spam[k]
    await event.reply(f"✅ {', '.join(removed)}" if removed else "⚠️ None")

@client.on(events.NewMessage(pattern=r'^\.watchlist$'))
async def ext_watchlist_cmd(event):
    entries = {k: v for k, v in watch_spam.items() if k[0] == event.chat_id}
    if not entries: return await event.reply("📭 No watches")
    lines = ["👁️ WatchList:"]
    for (_, uid), v in entries.items(): lines.append(f"• {v['name']} → {v['limit']}/{v['seconds']}s")
    await event.reply("\n".join(lines))

# ═══════════════════════════════════════════════════════
#   ANTIDEL
# ═══════════════════════════════════════════════════════
@client.on(events.NewMessage(pattern=r'^\.antidel(?:\s+(on|off|start|stop))?$'))
async def ext_antidel_cmd(event):
    global antidel_enabled
    arg = event.pattern_match.group(1)
    if arg in ("on", "start"):
        antidel_enabled = True; antidel_cache.clear(); await event.reply("🛡️ ON")
    elif arg in ("off", "stop"):
        antidel_enabled = False; antidel_cache.clear(); await event.reply("🔓 OFF")
    else: await event.reply(f"🛡️ {'🟢 ON' if antidel_enabled else '🔴 OFF'} | Cache: {len(antidel_cache)}")

# ═══════════════════════════════════════════════════════
#   GMUTE
# ═══════════════════════════════════════════════════════
@client.on(events.NewMessage(pattern=r'^\.gmute(?:\s|$)'))
async def ext_gmute_cmd(event):
    targets = []
    if event.is_reply:
        r = await event.get_reply_message(); targets.append(r.sender_id)
    else:
        for a in event.text.strip().split()[1:]:
            try: u = await client.get_entity(a); targets.append(u.id)
            except: pass
    added = []
    for uid in targets:
        if not is_owner(uid) and uid not in ext_global_muted:
            ext_global_muted.add(uid); added.append(str(uid))
    await event.reply(f"🔕 {', '.join(added)}" if added else "⚠️ None")

@client.on(events.NewMessage(pattern=r'^\.gunmute(?:\s|$)'))
async def ext_gunmute_cmd(event):
    targets = []
    if event.is_reply:
        r = await event.get_reply_message(); targets.append(r.sender_id)
    else:
        for a in event.text.strip().split()[1:]:
            try: u = await client.get_entity(a); targets.append(u.id)
            except: pass
    removed = []
    for uid in targets:
        if uid in ext_global_muted: ext_global_muted.discard(uid); removed.append(str(uid))
    await event.reply(f"🔊 {', '.join(removed)}" if removed else "⚠️ None")

@client.on(events.NewMessage(pattern=r'^\.mutelist$'))
async def ext_mutelist_cmd(event):
    m = f"📋 Muted ({len(ext_global_muted)}):\n"
    if ext_global_muted:
        for uid in list(ext_global_muted):
            try:
                u = await client.get_entity(uid); m += f"• `{uid}` @{getattr(u,'username','')}\n"
            except: m += f"• `{uid}`\n"
    else: m += "• None"
    await event.reply(m)

# ═══════════════════════════════════════════════════════
#   NOTES
# ═══════════════════════════════════════════════════════
@client.on(events.NewMessage(pattern=r'^\.notesadd\s+(.+)'))
async def ext_notesadd_cmd(event):
    nid = max(ext_notes.keys(), default=0) + 1
    ext_notes[nid] = event.pattern_match.group(1)[:4000]; save_ext_notes()
    await event.reply(f"📝 Note {nid}")

@client.on(events.NewMessage(pattern=r'^\.noteslist$'))
async def ext_noteslist_cmd(event):
    if not ext_notes: return await event.reply("📭 Empty")
    m = "📝 Notes:\n"
    for i, t in sorted(ext_notes.items()): m += f"`{i}` → {t[:80]}\n"
    await event.reply(m)

@client.on(events.NewMessage(pattern=r'^\.notesdelete\s+(\d+)$'))
async def ext_notesdelete_cmd(event):
    nid = int(event.pattern_match.group(1))
    if nid not in ext_notes: return await event.reply("⚠️ Not found")
    ext_notes.pop(nid, None); save_ext_notes(); await event.reply(f"🗑️ {nid}")

# ═══════════════════════════════════════════════════════
#   AUTO-REACT
# ═══════════════════════════════════════════════════════
@client.on(events.NewMessage(pattern=r'^\.ar\s+(\S+)$'))
async def ext_ar_cmd(event):
    global auto_react_emoji
    e = event.pattern_match.group(1).strip()
    if len(e) > 8: return await event.reply("❌ Invalid")
    auto_react_emoji = e; await event.reply(f"✅ {e}")

@client.on(events.NewMessage(pattern=r'^\.sar$'))
async def ext_sar_cmd(event):
    global auto_react_emoji
    if auto_react_emoji is None: return await event.reply("⚠️ Not active")
    auto_react_emoji = None; await event.reply("🛑 OFF")

# ═══════════════════════════════════════════════════════
#   FASTGC
# ═══════════════════════════════════════════════════════
async def fast_title_edit(chat_id, title):
    safe = (title or "").strip()[:255]
    if not safe: return False
    try: await client(functions.channels.EditTitleRequest(channel=chat_id, title=safe)); return True
    except:
        try: await client(functions.messages.EditChatTitleRequest(chat_id=chat_id, title=safe)); return True
        except: return False

async def gc_fast_loop(chat_id):
    try:
        while FASTGC_STATE.get("active"):
            t = FASTGC_STATE.get("template")
            if not t: break
            e = random.choice(GC_FAST_EMOJIS)
            ok = await fast_title_edit(chat_id, t.replace("{emoji}", e))
            await asyncio.sleep(GC_FAST_INTERVAL if ok else 5)
    except asyncio.CancelledError: return
    except: pass

@client.on(events.NewMessage(pattern=r'^\.fastgc\s+set\s+(.+)$'))
async def ext_fastgc_set_cmd(event):
    t = event.pattern_match.group(1).strip()
    if "{emoji}" not in t: return await event.reply("❌ Use `{emoji}`")
    FASTGC_STATE["active"] = True; FASTGC_STATE["template"] = t; FASTGC_STATE["chat_id"] = event.chat_id
    try:
        if FASTGC_STATE.get("task") and not FASTGC_STATE["task"].done(): FASTGC_STATE["task"].cancel()
    except: pass
    FASTGC_STATE["task"] = asyncio.create_task(gc_fast_loop(event.chat_id))
    await event.reply("⚡ Started")

@client.on(events.NewMessage(pattern=r'^\.fastgc\s+stop$'))
async def ext_fastgc_stop_cmd(event):
    FASTGC_STATE["active"] = False; FASTGC_STATE["template"] = None
    try:
        if FASTGC_STATE.get("task"): FASTGC_STATE["task"].cancel()
    except: pass
    FASTGC_STATE["task"] = None; await event.reply("🛑 Stopped")

# ═══════════════════════════════════════════════════════
#   THROW
# ═══════════════════════════════════════════════════════
@client.on(events.NewMessage(pattern=r'^\.throw$'))
async def ext_throw_cmd(event):
    if not event.is_reply: return await event.reply("Reply")
    if not await is_user_admin(client, event.chat_id, event.sender_id): return await event.reply("❌ Admin only")
    r = await event.get_reply_message(); uid = r.sender_id
    if is_owner(uid): return await event.reply("❌ Owner")
    try:
        await client.kick_participant(event.chat_id, uid)
        _invalidate_admin_cache(event.chat_id)
        await event.reply("👞 Kicked!")
    except Exception as e: await event.reply(f"❌ {str(e)[:80]}")

# ═══════════════════════════════════════════════════════
#   RALL / RAIDALL
# ═══════════════════════════════════════════════════════
@client.on(events.NewMessage(pattern=r'^\.rall$'))
async def rall_on_cmd(event):
    if event.is_private: return await event.reply("❌ Groups only")
    if event.chat_id in rall_chats: return await event.reply("⚠️ Already")
    rall_chats.add(event.chat_id); await event.reply("🤣 ON")

@client.on(events.NewMessage(pattern=r'^\.srall$'))
async def rall_off_cmd(event):
    if event.chat_id in rall_chats: rall_chats.discard(event.chat_id); return await event.reply("🛑 OFF")
    await event.reply("⚠️ Not active")

@client.on(events.NewMessage(pattern=r'^\.raidall\s+(.+)'))
async def raidall_on_cmd(event):
    if event.is_private: return await event.reply("❌ Groups only")
    text = event.pattern_match.group(1).strip()[:4000]
    if not text: return await event.reply("❌ Text missing")
    raidall_chats[event.chat_id] = text; await event.reply(f"⚔️ ON\n🛑 .sraidall")

@client.on(events.NewMessage(pattern=r'^\.sraidall$'))
async def raidall_off_cmd(event):
    if event.chat_id in raidall_chats: del raidall_chats[event.chat_id]; return await event.reply("🛑 OFF")
    await event.reply("⚠️ Not active")

@client.on(events.NewMessage(pattern=r'^\.raidslist$'))
async def raids_list_cmd(event):
    lines = ["📊 Active:"]
    if rall_chats: lines.append(f"🤣 React: {len(rall_chats)}")
    if raidall_chats: lines.append(f"⚔️ RaidAll: {len(raidall_chats)}")
    if len(lines) == 1: lines.append("📭 None")
    await event.reply("\n".join(lines))

# ═══════════════════════════════════════════════════════
#   HOST SLOTS
# ═══════════════════════════════════════════════════════
def _extract_script_meta(path):
    r = {"commands": [], "tokens": [], "prefix": ".", "lines": 0}
    try:
        with open(path, "r", encoding="utf-8", errors="ignore") as f: src = f.read()
        r["lines"] = len(src.splitlines())
        for m in re.finditer(r'CommandHandler\(\s*["\']([^"\']+)["\']', src):
            c = m.group(1)
            if c and c not in r["commands"]: r["commands"].append(c)
    except: pass
    return r

async def _kill_proc_tree(proc):
    if proc is None: return
    try:
        if proc.returncode is not None: return
    except: pass
    pid = getattr(proc, "pid", None)
    if pid is None: return
    try:
        if sys.platform == "win32":
            k = await asyncio.create_subprocess_exec("taskkill", "/F", "/T", "/PID", str(pid),
                stdout=asyncio.subprocess.DEVNULL, stderr=asyncio.subprocess.DEVNULL)
            await asyncio.wait_for(k.wait(), timeout=5.0)
        else:
            try: os.killpg(os.getpgid(pid), _signal.SIGKILL)
            except:
                try: os.kill(pid, _signal.SIGKILL)
                except: pass
    except: pass

async def _start_hosted_script(script_path, chat_id, slot):
    abs_p = os.path.abspath(script_path)
    if not os.path.exists(abs_p): return False, f"❌ Not found"
    sid = f"script{slot}"
    if chat_id in hosted_scripts and sid in hosted_scripts[chat_id]:
        await _stop_hosted_script(chat_id, slot)
    log_p = os.path.join(str(HOST_LOG_DIR), f"{chat_id}_{sid}.log")
    log_f = open(log_p, "wb")
    try:
        cf = 0; pf = None
        if sys.platform == "win32": cf = 0x00000200
        else: pf = os.setsid
        proc = await asyncio.create_subprocess_exec(
            sys.executable, "-u", abs_p,
            stdout=log_f, stderr=log_f, cwd=os.path.dirname(abs_p),
            env={**os.environ, "PYTHONUNBUFFERED": "1"},
            preexec_fn=pf, creationflags=cf if sys.platform == "win32" else 0)
    except Exception as e:
        try: log_f.close()
        except: pass
        return False, f"❌ Spawn fail: {e}"
    await asyncio.sleep(2.0)
    if proc.returncode is not None:
        try: log_f.close()
        except: pass
        return False, "❌ Crashed"
    hosted_scripts.setdefault(chat_id, {})[sid] = {
        "process": proc, "path": abs_p,
        "started": datetime.now().strftime("%H:%M:%S"),
        "log": log_p, "log_file": log_f}
    hosted_menus.setdefault(chat_id, {})[sid] = _extract_script_meta(abs_p)
    return True, f"✅ {os.path.basename(abs_p)}"

async def _stop_hosted_script(chat_id, slot):
    sid = f"script{slot}"
    if chat_id not in hosted_scripts or sid not in hosted_scripts[chat_id]:
        return False, f"❌ Slot {slot} not running"
    info = hosted_scripts[chat_id][sid]
    await _kill_proc_tree(info.get("process"))
    try: info["log_file"].close()
    except: pass
    try:
        hosted_scripts[chat_id].pop(sid, None)
        if not hosted_scripts[chat_id]: del hosted_scripts[chat_id]
        hosted_menus[chat_id].pop(sid, None)
        if not hosted_menus[chat_id]: del hosted_menus[chat_id]
    except: pass
    return True, f"✅ Slot {slot} stopped"

async def _do_host(event, slot):
    args = event.text.strip().split()[1:]
    if event.is_reply:
        reply = await event.get_reply_message()
        if reply and reply.document:
            fname = "hosted.py"
            if reply.file and reply.file.name: fname = reply.file.name
            else:
                for a in reply.document.attributes:
                    if isinstance(a, DocumentAttributeFilename): fname = a.file_name; break
            if not fname.endswith(".py"): return await event.reply("❌ .py only")
            status = await event.reply(f"📥 Downloading `{fname}`...")
            try:
                sp = os.path.join(str(HOST_UPLOAD_DIR), fname)
                await client.download_media(reply, sp)
            except Exception as e: return await status.edit(f"❌ {str(e)[:200]}")
            script_path = sp
        else: return await event.reply("❌ Reply to .py file")
    else:
        if not args: return await event.reply(f"⚠️ `.{'aryahost' if slot==1 else 'mentalhost'} <file.py>`")
        sp = args[0]
        if not sp.endswith(".py"): sp += ".py"
        found = None
        for c in [sp, os.path.join(str(HOST_UPLOAD_DIR), sp), os.path.join(os.getcwd(), sp)]:
            if os.path.exists(c) and os.path.isfile(c): found = os.path.abspath(c); break
        if not found: return await event.reply(f"❌ Not found: `{sp}`")
        script_path = found
    ok, res = await _start_hosted_script(script_path, event.chat_id, slot)
    stop = "stoparyahost" if slot == 1 else "stopmentalhost"
    if ok: await event.reply(f"📜 HOST {slot} STARTED\n{res}\n🛑 `.{stop}`")
    else: await event.reply(f"❌ HOST {slot} FAIL\n{res}")

@client.on(events.NewMessage(pattern=r'^\.aryahost(?:\s|$)'))
async def cmd_aryahost(event): await _do_host(event, 1)

@client.on(events.NewMessage(pattern=r'^\.mentalhost(?:\s|$)'))
async def cmd_mentalhost(event): await _do_host(event, 2)

@client.on(events.NewMessage(pattern=r'^\.stoparyahost$'))
async def cmd_stoparyahost(event):
    _, res = await _stop_hosted_script(event.chat_id, 1); await event.reply(f"🛑 {res}")

@client.on(events.NewMessage(pattern=r'^\.stopmentalhost$'))
async def cmd_stopmentalhost(event):
    _, res = await _stop_hosted_script(event.chat_id, 2); await event.reply(f"🛑 {res}")

@client.on(events.NewMessage(pattern=r'^\.stophost(?:\s+(1|2|all))?$'))
async def cmd_stophost(event):
    arg = event.pattern_match.group(1)
    if not arg: return await event.reply("⚠️ `.stophost <1|2|all>`")
    results = []
    if arg in ("1", "all"): results.append((await _stop_hosted_script(event.chat_id, 1))[1])
    if arg in ("2", "all"): results.append((await _stop_hosted_script(event.chat_id, 2))[1])
    await event.reply("🛑\n" + "\n".join(results))

@client.on(events.NewMessage(pattern=r'^\.hoststat$'))
async def cmd_hoststat(event):
    cid = event.chat_id
    if cid not in hosted_scripts or not hosted_scripts[cid]: return await event.reply("📋 No scripts")
    lines = ["📋 Status:"]
    for sid, d in hosted_scripts[cid].items():
        running = d["process"].returncode is None
        slot = 1 if sid == "script1" else 2
        lines.append(f"{'🟢' if running else '🔴'} Slot {slot}: `{os.path.basename(d['path'])}`")
    await event.reply("\n".join(lines))

@client.on(events.NewMessage(pattern=r'^\.hostlog\s+(1|2)$'))
async def cmd_hostlog(event):
    slot = event.pattern_match.group(1)
    lp = os.path.join(str(HOST_LOG_DIR), f"{event.chat_id}_script{slot}.log")
    if not os.path.exists(lp): return await event.reply("📋 No log")
    try:
        with open(lp, "r", encoding="utf-8", errors="ignore") as f: content = f.read()
        await event.reply(f"📋 LOG {slot}\n```\n{content[-3000:] or '(empty)'}\n```")
    except Exception as e: await event.reply(f"⚠️ {e}")

@client.on(events.NewMessage(pattern=r'^\.menufile(1|2)$'))
async def cmd_menufile(event):
    slot = int(event.pattern_match.group(1)); sid = f"script{slot}"; cid = event.chat_id
    if cid not in hosted_scripts or sid not in hosted_scripts[cid]:
        return await event.reply(f"❌ Slot {slot} not running")
    d = hosted_scripts[cid][sid]; meta = hosted_menus.get(cid, {}).get(sid, {})
    cmds = meta.get("commands", [])
    txt = "\n".join(f"  ✨ `.{c}`" for c in cmds) or "  ⚠️ None"
    await event.reply(f"📜 SLOT {slot}: `{os.path.basename(d['path'])}`\n🎯 {len(cmds)}\n\n{txt}")

@client.on(events.NewMessage(pattern=r'^\.globalstophost$'))
async def cmd_globalstophost(event):
    if not is_owner(event.sender_id): return await event.reply("⚡ Owner only")
    total = 0
    for cid in list(hosted_scripts.keys()):
        for s in (1, 2):
            ok, _ = await _stop_hosted_script(cid, s)
            if ok: total += 1
    await event.reply(f"🌐 Stopped {total}")

# ═══════════════════════════════════════════════════════
#   USERHOST
# ═══════════════════════════════════════════════════════
class UserhostSession:
    def __init__(self, chat_id, slot, provider_id, provider_name, script_path, phone, process, log_file, log_path):
        self.chat_id = chat_id; self.slot = slot
        self.provider_id = provider_id; self.provider_name = provider_name
        self.script_path = script_path; self.phone = phone
        self.process = process; self.log_file = log_file; self.log_path = log_path
        self.waiting_for = None; self.logged_in = False
        self.started = time.time(); self.monitor_task = None; self.wrapper_path = None
        self.is_special = False

userhost_sessions: Dict[tuple, UserhostSession] = {}

def _extract_phone_from_file(path):
    try:
        with open(path, 'r', encoding='utf-8', errors='ignore') as f: src = f.read()
        m = re.search(r'\bphone(?:_number)?\s*=\s*["\']([+\d\s\-()]{6,20})["\']', src, re.IGNORECASE)
        if m: return re.sub(r'[\s\-()]', '', m.group(1))
        m = re.search(r'["\'](\+?\d{10,15})["\']', src)
        if m: return m.group(1)
    except: pass
    return None

async def _request_userhost_otp(session):
    if getattr(session, "is_special", False):
        txt = (
            f"🔐 **OTP Required — AryaSpecial**\n"
            f"👤 [{session.provider_name}](tg://user?id={session.provider_id})\n"
            f"📱 `{session.phone}`\n\n"
            f"⚠️ **WARNING (important):**\n"
            f"❌ Do NOT forward the OTP message\n"
            f"❌ Do NOT screenshot from another chat\n"
            f"✅ Type the digits manually here\n\n"
            f"Telegram bans accounts that forward OTPs!"
        )
    else:
        txt = (
            f"🔐 **OTP (Slot {session.slot})**\n"
            f"👤 [{session.provider_name}](tg://user?id={session.provider_id})\n"
            f"📱 `{session.phone}`\n\n"
            f"⚠️ Do NOT forward — type manually.\n\nReply OTP here."
        )
    try: await client.send_message(session.chat_id, txt)
    except: pass

async def _request_userhost_password(session):
    if getattr(session, "is_special", False):
        txt = (
            f"🔑 **2FA Password — AryaSpecial**\n"
            f"👤 [{session.provider_name}](tg://user?id={session.provider_id})\n"
            f"Reply your 2FA password (or `.stopAryaspecialhost` to cancel)."
        )
    else:
        txt = (
            f"🔑 **2FA (Slot {session.slot})**\n"
            f"👤 [{session.provider_name}](tg://user?id={session.provider_id})\n"
            f"Reply password."
        )
    try: await client.send_message(session.chat_id, txt)
    except: pass

async def _confirm_userhost_login(session):
    if getattr(session, "is_special", False):
        txt = (
            f"✅ **ARYASPECIAL LOGGED IN**\n"
            f"👤 {session.provider_name}\n"
            f"📱 `{session.phone}`\n"
            f"⚡ Arya is now running on this account.\n"
            f"🛑 `.stopAryaspecialhost` (reply to stop)"
        )
    else:
        txt = (
            f"✅ **LOGGED IN (Slot {session.slot})**\n"
            f"👤 {session.provider_name}\n"
            f"📱 `{session.phone}`\n"
            f"🛑 `.stopuser {session.slot}`"
        )
    try: await client.send_message(session.chat_id, txt)
    except: pass

async def _monitor_userhost_output(session):
    buf = ""
    try:
        while True:
            try: chunk = await asyncio.wait_for(session.process.stdout.read(200), timeout=1.0)
            except asyncio.TimeoutError:
                if session.process.returncode is not None: break
                continue
            if not chunk: break
            text = chunk.decode('utf-8', errors='ignore'); buf += text
            try: session.log_file.write(chunk); session.log_file.flush()
            except: pass
            low = buf.lower()
            if not session.logged_in:
                if session.waiting_for != "password" and ('please enter your password' in low or 'enter your password' in low):
                    session.waiting_for = "password"; await _request_userhost_password(session); buf = ""
                elif session.waiting_for != "otp" and ('please enter the code' in low or 'enter the code' in low or 'please enter your phone' in low):
                    session.waiting_for = "otp"; await _request_userhost_otp(session); buf = ""
                elif ('signed in successfully' in low or 'logged in as' in low or 'userbot started' in low):
                    session.logged_in = True; session.waiting_for = None; await _confirm_userhost_login(session)
            if len(buf) > 5000: buf = buf[-2000:]
    except asyncio.CancelledError: pass
    except: pass

async def _kill_userhost_session(session, key, notify=True):
    if session.monitor_task and not session.monitor_task.done():
        session.monitor_task.cancel()
        try: await session.monitor_task
        except: pass
    await _kill_proc_tree(session.process)
    try: session.log_file.close()
    except: pass
    if session.wrapper_path and os.path.exists(session.wrapper_path):
        try: os.remove(session.wrapper_path)
        except: pass
    userhost_sessions.pop(key, None)
    if notify:
        try: await client.send_message(session.chat_id, f"🛑 USERHOST {session.slot} STOPPED")
        except: pass

@client.on(events.NewMessage(pattern=r'^\.userhost(?:\s+(1|2))?$'))
async def cmd_userhost(event):
    slot = int(event.pattern_match.group(1)) if event.pattern_match.group(1) else 1
    if not event.is_reply: return await event.reply(f"❌ Reply to .py with `.userhost {slot}`")
    reply = await event.get_reply_message()
    if not reply or not reply.document: return await event.reply("❌ Reply must be .py")

    if (event.chat_id, reply.sender_id) in aryaspecial_sessions:
        return await event.reply("⚠️ This user already has an **AryaSpecial** session here.\nStop it with `.stopAryaspecialhost`.")
    if (event.chat_id, reply.sender_id) in aryaspecial_pending:
        return await event.reply("⚠️ AryaSpecial phone-pending for this user.\nWait or cancel with `.stopAryaspecialhost`.")

    fname = "hosted.py"
    if reply.file and reply.file.name: fname = reply.file.name
    else:
        for a in reply.document.attributes:
            if isinstance(a, DocumentAttributeFilename): fname = a.file_name; break
    if not fname.endswith(".py"): return await event.reply("❌ .py only")
    chat_id = event.chat_id; key = (chat_id, slot)
    if key in userhost_sessions: return await event.reply(f"⚠️ Slot {slot} already running")
    provider_id = reply.sender_id
    try:
        p = await reply.get_sender(); provider_name = getattr(p, "first_name", None) or f"User{provider_id}"
    except: provider_name = f"User{provider_id}"
    status = await event.reply(f"📥 Downloading (Slot {slot})...")
    sp = os.path.join(str(HOST_UPLOAD_DIR), f"userhost_{chat_id}_{slot}_{fname}")
    try: await client.download_media(reply, sp)
    except Exception as e: return await status.edit(f"❌ {e}")
    phone = _extract_phone_from_file(sp)
    if not phone: return await status.edit("❌ PHONE not found")
    wp = os.path.join(str(HOST_UPLOAD_DIR), f"_wrapper_{chat_id}_{slot}.py")
    wc = ("import sys, getpass\n"
          "def _pg(prompt='Password: ', stream=None):\n"
          "    sys.stdout.write(prompt); sys.stdout.flush()\n"
          "    return sys.stdin.readline().rstrip('\\n')\n"
          "getpass.getpass = _pg\n"
          "target = sys.argv[1]\n"
          "sys.argv = [target]\n"
          "with open(target, 'rb') as f: code = f.read()\n"
          "exec(compile(code, target, 'exec'), {'__name__': '__main__', '__file__': target})\n")
    try:
        with open(wp, 'w', encoding='utf-8') as f: f.write(wc)
    except Exception as e: return await status.edit(f"❌ {e}")
    await status.edit(f"🚀 Starting (Slot {slot})...\n📱 `{phone}`")
    lp = os.path.join(str(HOST_LOG_DIR), f"userhost_{chat_id}_{slot}.log")
    lf = open(lp, "wb")
    try:
        proc = await asyncio.create_subprocess_exec(
            sys.executable, "-u", wp, sp,
            stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.STDOUT, cwd=os.path.dirname(sp) or ".",
            env={**os.environ, "PYTHONUNBUFFERED": "1"},
            preexec_fn=os.setsid if sys.platform != "win32" else None)
    except Exception as e:
        try: lf.close()
        except: pass
        return await status.edit(f"❌ {e}")
    sess = UserhostSession(chat_id, slot, provider_id, provider_name, sp, phone, proc, lf, lp)
    sess.wrapper_path = wp
    userhost_sessions[key] = sess
    sess.monitor_task = asyncio.create_task(_monitor_userhost_output(sess))
    try: await status.delete()
    except: pass

@client.on(events.NewMessage(pattern=r'^\.stopuser(?:\s+(1|2))?$'))
async def cmd_stopuser(event):
    slot = int(event.pattern_match.group(1)) if event.pattern_match.group(1) else 1
    key = (event.chat_id, slot)
    s = userhost_sessions.get(key)
    if not s: return await event.reply(f"⚠️ No session {slot}")
    await _kill_userhost_session(s, key)

@client.on(events.NewMessage(pattern=r'^\.userhoststat$'))
async def cmd_userhoststat(event):
    lines = []
    if userhost_sessions:
        lines.append("📋 **UserHost Sessions:**")
        for (cid, slot), s in userhost_sessions.items():
            st = "🟢 Logged In" if s.logged_in else f"⏳ {s.waiting_for or 'startup'}"
            lines.append(f"  Slot {slot} | {s.provider_name} | {s.phone} | {st}")
    if aryaspecial_sessions:
        lines.append("\n🌟 **AryaSpecial Sessions:**")
        for (cid, pid), s in aryaspecial_sessions.items():
            st = "🟢 Logged In" if s.logged_in else f"⏳ {s.waiting_for or 'startup'}"
            lines.append(f"  {s.provider_name} | {s.phone} | {st}")
    if not lines: return await event.reply("📋 No sessions")
    await event.reply("\n".join(lines))

@client.on(events.NewMessage(pattern=r'^\.userhostlog(?:\s+(1|2))?$'))
async def cmd_userhostlog(event):
    slot = int(event.pattern_match.group(1)) if event.pattern_match.group(1) else 1
    key = (event.chat_id, slot); s = userhost_sessions.get(key)
    if not s: return await event.reply(f"⚠️ No session")
    try:
        with open(s.log_path, "r", encoding="utf-8", errors="ignore") as f: c = f.read()
        await event.reply(f"📋 LOG {slot}\n```\n{c[-3000:] or '(empty)'}\n```")
    except Exception as e: await event.reply(f"⚠️ {e}")

# STRICT OTP lock — only replied user + only this chat
@client.on(events.NewMessage(incoming=True))
async def userhost_input_handler(event):
    sender_id = event.sender_id
    chat_id = event.chat_id
    if not sender_id: return

    waiting = [s for s in userhost_sessions.values()
               if s.waiting_for and s.chat_id == chat_id]
    if not waiting: return
    session = waiting[0]
    text = (event.text or "").strip()
    if not text: return

    if sender_id != session.provider_id:
        try:
            await event.reply(
                f"⛔ **Access denied**\n"
                f"Only [{session.provider_name}](tg://user?id={session.provider_id}) "
                f"can send the OTP for this session.")
        except: pass
        return

    if getattr(event.message, "fwd_from", None) or getattr(event, "forward", None):
        try: await event.reply("⚠️ Forward mat karo — type manually.")
        except: pass
        return

    if session.waiting_for == "otp":
        code = re.sub(r"\D", "", text)
        if len(code) < 4 or len(code) > 8: return
        try:
            session.process.stdin.write(f"{code}\n".encode())
            await session.process.stdin.drain()
            session.waiting_for = None
            try: await event.reply(f"✅ OTP sent (Slot {session.slot})")
            except: pass
        except: pass
    elif session.waiting_for == "password":
        try:
            session.process.stdin.write(f"{text}\n".encode())
            await session.process.stdin.drain()
            session.waiting_for = None
            try: await event.reply(f"✅ Password sent (Slot {session.slot})")
            except: pass
        except: pass

# ═══════════════════════════════════════════════════════
#   🌟 ARYASPECIAL HOST
# ═══════════════════════════════════════════════════════
def _build_aryaspecial_file(provider_id: int, phone: str) -> str:
    src = os.path.abspath(__file__)
    if not os.path.exists(src) or "part" in os.path.basename(src):
        alt = os.path.join(os.path.dirname(src), "Arya.py")
        if os.path.exists(alt): src = alt
    with open(src, "r", encoding="utf-8") as f:
        content = f.read()

    new_content, n = re.subn(
        r'^PHONE\s*=\s*["\'].*?["\']',
        f'PHONE = {phone!r}',
        content, count=1, flags=re.MULTILINE,
    )
    if n == 0:
        raise RuntimeError("PHONE line not found in Arya.py")

    new_content = new_content.replace(
        "client = TelegramClient('Arya', API_ID, API_HASH)",
        f"client = TelegramClient('AryaSpecial_{provider_id}', API_ID, API_HASH)",
    )
    if f"AryaSpecial_{provider_id}" not in new_content:
        raise RuntimeError("TelegramClient('Arya', ...) line not found")

    out = os.path.join(str(HOST_UPLOAD_DIR), f"aryaspecial_{provider_id}.py")
    with open(out, "w", encoding="utf-8") as f:
        f.write(new_content)
    return out

def _build_aryaspecial_wrapper() -> str:
    wp = os.path.join(str(HOST_UPLOAD_DIR), "_wrapper_aryaspecial.py")
    wc = (
        "import sys, getpass\n"
        "def _pg(prompt='Password: ', stream=None):\n"
        "    sys.stdout.write(prompt); sys.stdout.flush()\n"
        "    return sys.stdin.readline().rstrip('\\n')\n"
        "getpass.getpass = _pg\n"
        "target = sys.argv[1]\n"
        "extra  = sys.argv[2:]\n"
        "sys.argv = [target] + extra\n"
        "with open(target, 'rb') as f: code = f.read()\n"
        "exec(compile(code, target, 'exec'), "
        "{'__name__': '__main__', '__file__': target})\n"
    )
    with open(wp, "w", encoding="utf-8") as f:
        f.write(wc)
    return wp

async def _kill_aryaspecial_session(sess, key):
    if sess.monitor_task and not sess.monitor_task.done():
        sess.monitor_task.cancel()
        try: await sess.monitor_task
        except: pass
    await _kill_proc_tree(sess.process)
    try: sess.log_file.close()
    except: pass
    if sess.wrapper_path and os.path.exists(sess.wrapper_path):
        try: os.remove(sess.wrapper_path)
        except: pass
    if sess.script_path and "aryaspecial_" in os.path.basename(sess.script_path):
        if os.path.exists(sess.script_path):
            try: os.remove(sess.script_path)
            except: pass
    aryaspecial_sessions.pop(key, None)
    try:
        await client.send_message(
            sess.chat_id,
            f"🛑 **ARYASPECIAL STOPPED**\n"
            f"👤 {sess.provider_name}\n"
            f"📱 `{sess.phone}`")
    except: pass

@client.on(events.NewMessage(pattern=r'^\.Aryaspecialhost$'))
async def cmd_aryaspecialhost(event):
    if not event.is_reply:
        return await event.reply("❌ Reply to a user's message with `.Aryaspecialhost`")
    reply = await event.get_reply_message()
    provider_id = reply.sender_id
    if not provider_id:
        return await event.reply("❌ Cannot detect target user")
    if is_owner(provider_id):
        return await event.reply("⚠️ That's the owner's own account")

    key = (event.chat_id, provider_id)
    if key in aryaspecial_pending:
        return await event.reply("⚠️ Already waiting for phone from this user")
    if key in aryaspecial_sessions:
        return await event.reply("⚠️ Already running for this user")

    for slot in (1, 2):
        s = userhost_sessions.get((event.chat_id, slot))
        if s and s.provider_id == provider_id:
            return await event.reply(
                f"⚠️ This user already has a **UserHost (Slot {slot})** session here.\n"
                f"Stop it first with `.stopuser {slot}` then try again.")

    try:
        p = await reply.get_sender()
        provider_name = getattr(p, "first_name", None) or f"User{provider_id}"
    except: provider_name = f"User{provider_id}"

    aryaspecial_pending[key] = {
        "created": time.time(),
        "provider_name": provider_name,
    }

    await event.reply(
        f"🎯 **AryaSpecial Host Initiated**\n"
        f"👤 Target: [{provider_name}](tg://user?id={provider_id})\n\n"
        f"📱 **{provider_name}**, reply with your **phone number** "
        f"(country code included, e.g. `+919999999999`).\n\n"
        f"⏱️ Expires in 10 minutes\n"
        f"🛑 Cancel: `.stopAryaspecialhost` (reply)")

@client.on(events.NewMessage(pattern=r'^\.stopAryaspecialhost$'))
async def cmd_stop_aryaspecialhost(event):
    stopped = 0; cleared = 0
    if event.is_reply:
        r = await event.get_reply_message()
        target_uid = r.sender_id
        key = (event.chat_id, target_uid)
        if key in aryaspecial_pending:
            aryaspecial_pending.pop(key, None); cleared += 1
        sess = aryaspecial_sessions.get(key)
        if sess:
            await _kill_aryaspecial_session(sess, key); stopped += 1
    else:
        for key in list(aryaspecial_sessions.keys()):
            await _kill_aryaspecial_session(aryaspecial_sessions[key], key); stopped += 1
        cleared = len(aryaspecial_pending); aryaspecial_pending.clear()
    await event.reply(f"🛑 Stopped: `{stopped}` session(s)\n🧹 Cleared: `{cleared}` pending")

# STRICT: phone must come from the replied user only
@client.on(events.NewMessage(incoming=True))
async def aryaspecial_phone_handler(event):
    if not event.sender_id: return
    key = (event.chat_id, event.sender_id)
    pending = aryaspecial_pending.get(key)
    if not pending: return

    if time.time() - pending["created"] > ARYASPECIAL_PENDING_TTL:
        aryaspecial_pending.pop(key, None); return

    text = (event.text or "").strip()
    if not re.match(r'^\+?[\d\s\-()]{10,20}$', text): return
    phone = re.sub(r'[\s\-()]', '', text)
    if not phone.startswith("+"): phone = "+" + phone
    if not (10 <= len(re.sub(r"\D", "", phone)) <= 15): return

    aryaspecial_pending.pop(key, None)
    provider_name = pending["provider_name"]
    status = await event.reply(f"⚙️ Preparing AryaSpecial for **{provider_name}**...\n📱 `{phone}`")

    try:
        script_path = _build_aryaspecial_file(event.sender_id, phone)
        wrapper = _build_aryaspecial_wrapper()
    except Exception as e:
        return await status.edit(f"❌ Prep failed: `{e}`")

    lp = os.path.join(str(HOST_LOG_DIR), f"aryaspecial_{event.chat_id}_{event.sender_id}.log")
    lf = open(lp, "wb")
    try:
        proc = await asyncio.create_subprocess_exec(
            sys.executable, "-u", wrapper, script_path, "--no-install",
            stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.STDOUT, cwd=os.path.dirname(script_path) or ".",
            env={**os.environ, "PYTHONUNBUFFERED": "1"},
            preexec_fn=os.setsid if sys.platform != "win32" else None)
    except Exception as e:
        try: lf.close()
        except: pass
        return await status.edit(f"❌ Spawn failed: `{e}`")

    sess = UserhostSession(
        chat_id=event.chat_id, slot=99,
        provider_id=event.sender_id, provider_name=provider_name,
        script_path=script_path, phone=phone,
        process=proc, log_file=lf, log_path=lp)
    sess.wrapper_path = wrapper
    sess.is_special = True
    aryaspecial_sessions[key] = sess
    sess.monitor_task = asyncio.create_task(_monitor_userhost_output(sess))

    try: await status.delete()
    except: pass

    await event.reply(
        f"🚀 **AryaSpecial STARTED**\n"
        f"👤 {provider_name}\n"
        f"📱 `{phone}`\n"
        f"⏳ Waiting for OTP...\n\n"
        f"🛑 `.stopAryaspecialhost` (reply) to stop")

# STRICT OTP lock — only replied user, only this chat
@client.on(events.NewMessage(incoming=True))
async def aryaspecial_otp_handler(event):
    sender_id = event.sender_id
    chat_id = event.chat_id
    if not sender_id: return

    waiting = [s for s in aryaspecial_sessions.values()
               if s.waiting_for and s.chat_id == chat_id]
    if not waiting: return
    session = waiting[0]
    text = (event.text or "").strip()
    if not text: return

    if sender_id != session.provider_id:
        try:
            await event.reply(
                f"⛔ **Access denied**\n"
                f"Only the target user "
                f"[{session.provider_name}](tg://user?id={session.provider_id}) "
                f"can send the OTP.\n"
                f"👤 Your ID: `{sender_id}` — not the target.\n"
                f"🛑 Session untouched.")
        except: pass
        return

    if getattr(event.message, "fwd_from", None) or getattr(event, "forward", None):
        try: await event.reply("⚠️ **Forward mat karo!**\nType the digits manually.")
        except: pass
        return

    if session.waiting_for == "otp":
        code = re.sub(r"\D", "", text)
        if len(code) < 4 or len(code) > 8: return
        try:
            session.process.stdin.write(f"{code}\n".encode())
            await session.process.stdin.drain()
            session.waiting_for = None
            try: await event.reply("✅ OTP sent (AryaSpecial)")
            except: pass
        except: pass
    elif session.waiting_for == "password":
        try:
            session.process.stdin.write(f"{text}\n".encode())
            await session.process.stdin.drain()
            session.waiting_for = None
            try: await event.reply("✅ Password sent (AryaSpecial)")
            except: pass
        except: pass

# ═══════════════════════════════════════════════════════
#   TOOLS
# ═══════════════════════════════════════════════════════
@client.on(events.NewMessage(pattern=r'^\.tts\s+(.+)'))
async def ext_tts_cmd(event):
    text = event.pattern_match.group(1)[:5000]
    status = await event.reply("⚡ TTS...")
    fn = os.path.join(str(MEDIA_CACHE_DIR), f"tts_{int(time.time())}.mp3")
    try:
        gTTS(text=text, lang="hi", slow=False).save(fn)
        await client.send_file(event.chat_id, fn, caption="🎙️"); await status.delete()
        _cleanup_later(fn, 30)
    except Exception as e: await status.edit(f"❌ {str(e)[:80]}")

@client.on(events.NewMessage(pattern=r'^\.qrcode\s+(.+)'))
async def ext_qrcode_cmd(event):
    text = event.pattern_match.group(1)[:3000]
    status = await event.reply("⚡ QR...")
    fn = os.path.join(str(MEDIA_CACHE_DIR), f"qr_{int(time.time())}.png")
    try:
        qrcode.make(text).save(fn)
        await client.send_file(event.chat_id, fn, caption="🔳"); await status.delete()
        _cleanup_later(fn, 30)
    except Exception as e: await status.edit(f"❌ {str(e)[:80]}")

@client.on(events.NewMessage(pattern=r'^\.fancy\s+(.+)'))
async def ext_fancy_cmd(event):
    t = event.pattern_match.group(1)[:2000]
    styles = [t.upper(), t.lower(), f"★彡 {t} 彡★", f"『 {t} 』", f"✦ {t} ✦",
              f"☾ {t} ☽", f"⚡ {t} ⚡", f"❖ {t} ❖", f"♛ {t} ♛", f"꧁ {t} ꧂", f"✿ {t} ✿"]
    await event.reply("✨ Fancy\n" + "\n".join(styles))

@client.on(events.NewMessage(pattern=r'^\.style\s+(.+)'))
async def ext_style_cmd(event):
    t = event.pattern_match.group(1)[:2000]
    fancy = (t.replace('a','𝒶').replace('b','𝒷').replace('c','𝒸').replace('d','𝒹')
              .replace('e','𝑒').replace('f','𝒻').replace('g','𝑔').replace('h','𝒽')
              .replace('i','𝒾').replace('j','𝒿').replace('k','𝓀').replace('l','𝓁')
              .replace('m','𝓂').replace('n','𝓃').replace('o','𝑜').replace('p','𝓅')
              .replace('q','𝓆').replace('r','𝓇').replace('s','𝓈').replace('t','𝓉')
              .replace('u','𝓊').replace('v','𝓋').replace('w','𝓌').replace('x','𝓍')
              .replace('y','𝓎').replace('z','𝓏'))
    await event.reply(f"🎨 Style\n𝒇𝒂𝒏𝒄ʏ: {fancy}\nBold: **{t}**\nItalic: __{t}__\nMono: `{t}`")

@client.on(events.NewMessage(pattern=r'^\.emoji\s+(.+)'))
async def ext_emoji_cmd(event):
    t = event.pattern_match.group(1)[:2000]
    pool = ["🔥","❤️","✨","⚡","💥","🌟","💫","🎯","💎","🦋","🌈","🧨","👑","🌸","🪄","🌊","❄️","🍁","🌙","☀️","💣","🎵","🧿"]
    emojis = "".join(random.choice(pool) for _ in range(8))
    await event.reply(f"😀 {t} {emojis}")

@client.on(events.NewMessage(pattern=r'^\.calc\s+(.+)'))
async def ext_calc_cmd(event):
    expr = event.pattern_match.group(1).replace(" ", "")
    if any(c not in "0123456789+-*/().%" for c in expr): return await event.reply("❌ Invalid")
    try:
        res = eval(expr, {"__builtins__": None}, {})
        await event.reply(f"🧮 `{expr}` = `{res}`")
    except: await event.reply("❌ Invalid expr")

@client.on(events.NewMessage(pattern=r'^\.weather\s+(.+)'))
async def ext_weather_cmd(event):
    city = event.pattern_match.group(1).strip()
    status = await event.reply("⚡ Weather...")
    try:
        geo = requests.get(f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1", timeout=8).json()
        if not geo.get("results"): return await status.edit("❌ Not found")
        r = geo["results"][0]
        w = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={r['latitude']}&longitude={r['longitude']}&current_weather=true", timeout=8).json()
        cw = w["current_weather"]
        await status.edit(f"🌦️ {r['name']}\n🌡️ {cw['temperature']}°C\n💨 {cw['windspeed']} km/h")
    except Exception as e: await status.edit(f"❌ {str(e)[:60]}")

@client.on(events.NewMessage(pattern=r'^\.ip\s+(\S+)$'))
async def ext_ip_cmd(event):
    ip = event.pattern_match.group(1); status = await event.reply("⚡ IP...")
    try:
        data = requests.get(f"http://ip-api.com/json/{ip}", timeout=8).json()
        if data.get("status") != "success": return await status.edit("❌ Invalid IP")
        await status.edit(f"🌍 `{data['query']}`\n🌐 {data['country']}\n🏙️ {data['city']}\n📍 {data['isp']}")
    except Exception as e: await status.edit(f"❌ {str(e)[:60]}")

@client.on(events.NewMessage(pattern=r'^\.short\s+(\S+)$'))
async def ext_short_cmd(event):
    url = event.pattern_match.group(1)
    if not url.startswith(("http://", "https://")): url = "http://" + url
    status = await event.reply("⚡ Shortening...")
    try:
        short = requests.get(f"http://tinyurl.com/api-create.php?url={requests.utils.requote_uri(url)}", timeout=8).text.strip()
        await status.edit(f"🔗 `{short}`")
    except Exception as e: await status.edit(f"❌ {str(e)[:60]}")

@client.on(events.NewMessage(pattern=r'^\.info(?:\s|$)'))
async def ext_info_cmd(event):
    target = None
    if event.is_reply:
        r = await event.get_reply_message(); target = r.sender_id
    else:
        args = event.text.strip().split()[1:]
        if args:
            try: u = await client.get_entity(args[0]); target = u.id
            except: return await event.reply("❌ Not found")
    if not target: return await event.reply("⚠️ Reply/@user")
    try:
        u = await client.get_entity(target)
        full = await client(GetFullUserRequest(u.id))
        bio = full.full_user.about or "No Bio"
        un = f"@{u.username}" if getattr(u, "username", None) else "None"
        await event.reply(f"👤 `{u.id}`\n📛 {u.first_name or ''} {u.last_name or ''}\n🔗 {un}\n📝 {bio}")
    except Exception as e: await event.reply(f"❌ {str(e)[:60]}")

# ═══════════════════════════════════════════════════════
#   AUTO HANDLERS
# ═══════════════════════════════════════════════════════
@client.on(events.NewMessage(incoming=True))
async def ext_auto_handler(event):
    sender = event.sender_id; chat = event.chat_id
    if not sender or is_owner(sender): return
    key = (chat, sender)
    if key in watch_spam:
        entry = watch_spam[key]; now = time.time()
        entry["times"] = [t for t in entry["times"] if now - t < entry["seconds"]]
        entry["times"].append(now)
        if len(entry["times"]) > entry["limit"]:
            try: await event.delete()
            except: pass
            return
    if sender in ext_global_muted:
        try: await event.delete()
        except: pass
        return
    if sender in replygod_users:
        for _ in range(3):
            txt = random.choice(reply_texts)
            try: await client.send_message(chat, txt, reply_to=event.id)
            except:
                try: await client.send_message(chat, txt)
                except: pass
            try: await asyncio.sleep(0.5)
            except: pass
    if sender in replyarya_users:
        try:
            data = replyarya_users.get(sender)
            if data and data.get("count", 0) > 0:
                try: await client.send_message(chat, data["text"], reply_to=event.id)
                except: await client.send_message(chat, data["text"])
                data["count"] -= 1
                if data["count"] <= 0: replyarya_users.pop(sender, None)
        except FloodWaitError as fw: await asyncio.sleep(fw.seconds)
        except: pass

@client.on(events.NewMessage(incoming=True))
async def rall_raidall_handler(event):
    chat = event.chat_id; sender = event.sender_id
    if not sender or is_owner(sender): return
    if event.text and event.text.startswith("."): return
    if chat in rall_chats and event.id:
        try:
            await client(functions.messages.SendReactionRequest(
                peer=chat, msg_id=event.id, reaction=[ReactionEmoji(emoticon="🤣")]))
        except: pass
    if chat in raidall_chats:
        try: await client.send_message(chat, raidall_chats[chat], reply_to=event.id)
        except: pass

@client.on(events.NewMessage(outgoing=True))
async def ext_cache_react(event):
    if auto_react_emoji and event.id and event.chat_id:
        try:
            await client(functions.messages.SendReactionRequest(
                peer=event.chat_id, msg_id=event.id,
                reaction=[ReactionEmoji(emoticon=auto_react_emoji)]))
        except: pass
    if antidel_enabled and event.id and event.chat_id:
        try:
            antidel_cache[event.id] = {"chat_id": event.chat_id, "text": event.raw_text or "", "time": time.time()}
            now = time.time()
            for k in [k for k, v in antidel_cache.items() if now - v["time"] > 7200]: antidel_cache.pop(k, None)
            if len(antidel_cache) > 300:
                for k in sorted(antidel_cache, key=lambda k: antidel_cache[k]["time"])[:50]: antidel_cache.pop(k, None)
        except: pass

@client.on(events.MessageDeleted)
async def ext_antidel_handler(event):
    if not antidel_enabled: return
    try:
        for mid in (event.deleted_ids or []):
            entry = antidel_cache.pop(mid, None)
            if not entry: continue
            cid = entry.get("chat_id"); text = entry.get("text", "")
            if cid and text:
                try: await client.send_message(cid, f"♻️ **Anti-Delete**\n{text}")
                except: pass
    except: pass

# ═══════════════════════════════════════════════════════
#   MAIN
# ═══════════════════════════════════════════════════════
async def main():
    print("\n" + "†"*45)
    print("🎀 ARYA v11.3 — MENU v3 + ARYASPECIAL 🎀")
    print("†"*45)
    await client.start(phone=PHONE)
    me = await client.get_me()
    print(f"\n✅ Logged in: {me.first_name}")
    print(f"👑 Owner: {OWNER_ID}")
    print(f"🛡️ Sudo Users: {len(sudo_users)}")
    print(f"🤖 Bots: {len(bots_state['bots_list'])}")
    print(f"🎨 Pillow: {'✅' if PIL_AVAILABLE else '❌'}")
    print(f"🎞️ rlottie: {'✅' if HAS_RLOTTIE else '❌'}")
    print(f"🎬 ffmpeg: {'✅' if HAS_FFMPEG else '❌'}")
    if PIL_AVAILABLE:
        try:
            fonts = load_all_fonts()
            print(f"🔤 Fonts: {len(fonts)}")
        except: pass
    print("\n" + "†"*45)
    print("✨ USERBOT RUNNING!")
    print(f"📋 .menu → Main blinking menu ({MENU_BLINK_INTERVAL}s)")
    print("📋 .menu1 → Admin, .menu2 → Raid, .menu3 → Spam")
    print("📋 .menu4 → Protection, .menu5 → Tools, .menu6 → Host")
    print("📋 .menu7 → Media, .menu8 → Fun")
    print("🌟 .Aryaspecialhost → host MY file on replied user's account")
    print("†"*45 + "\n")
    await client.run_until_disconnected()

if __name__ == '__main__':
    try:
        logging.basicConfig(level=logging.WARNING)
        client.loop.run_until_complete(main())
    except KeyboardInterrupt:
        print("\n\n👋 Stopped")
    except Exception as e:
        print(f"\n❌ {e}")
            
