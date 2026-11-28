import ssl
ssl._create_default_https_context = ssl._create_unverified_context

import asyncio
import json
import os
import glob
import random
import logging
import time
import re
import math
import base64
import itertools
from collections import deque
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Set
from telethon import TelegramClient, events, functions, utils
from telethon.tl.functions.channels import InviteToChannelRequest, EditAdminRequest, EditBannedRequest
from telethon.tl.functions.messages import AddChatUserRequest, EditChatAdminRequest, CreateChatRequest, EditChatPhotoRequest
from telethon.tl.functions.photos import UploadProfilePhotoRequest, DeletePhotosRequest
from telethon.tl.functions.contacts import BlockRequest
from telethon.tl.functions.users import GetFullUserRequest
from telethon.tl.types import ChatAdminRights, ChatBannedRights, ChannelParticipantsAdmins, PeerUser, InputPeerChannel, InputChatUploadedPhoto, Channel, Chat
from telethon.errors import FloodWaitError, RPCError, MessageNotModifiedError
from telethon import Button

# Try to import google search dependencies
try:
    from googlesearch import search
    GOOGLE_SEARCH_AVAILABLE = True
except ImportError:
    GOOGLE_SEARCH_AVAILABLE = False

# ==================== CONFIGURATION ====================
API_ID = 31629262
API_HASH = 'd42c2ddf8d858a0472b5699fe26ebb14'
PHONE = '+919872308407'

OWNER_ID = 8921622144
EONIX_BOT_OWNER = 8921622144
CHAT_ID = 8921622144
DEFAULTUSER = "𓆩𝐒𝚄𝙺𝚄𝙽𝐀☘️"

# RAID Configuration
RAID_DELAY = 2  # Default 2 second delay between replies

# Bot List - 10 bots (bot1 to bot10)
BOTS = [
    "lordsukunanc11bot"
]

# Directories
PROJECT_ROOT = Path(__file__).parent
DB_DIR = PROJECT_ROOT / "DB"
DB_DIR.mkdir(exist_ok=True)

# Files
SAFE_USERS_FILE = DB_DIR / "safe_users.json"
AUTO_DELETE_FILE = DB_DIR / "auto_delete.json"
DELETE_USERS_FILE = DB_DIR / "delete_users.json"
AFK_USERS_FILE = DB_DIR / "afk_users.json"
AFK_STATS_FILE = DB_DIR / "afk_stats.json"
ADMIN_ONLY_FILE = DB_DIR / "admin_only.json"
PM_DELETE_FILE = DB_DIR / "pm_delete.json"
ASSISTANT_DB_FILE = DB_DIR / "assistant_db.json"
BOT_LIST_FILE = DB_DIR / "bot_list.json"

# Default PM permit picture
DEFAULT_PMPERMIT_PIC = "pic.jpg"

# AFK Quotes
AFK_QUOTES = [
    "🚶‍♂️ Taking a break, be back soon!", "⏳ AFK - Away From the Keyboard momentarily.",
    "🔜 Stepped away, but I'll return shortly.", "👋 Gone for a moment, not forgotten.",
    "🌿 Taking a breather, back in a bit.", "📵 Away for a while, feel free to leave a message!",
]

# RAID Templates
RAID_BANNER = "🎭 ═══════════════════════════════════════ 🎭\n      𝗔𝗥𝗬𝗔 𝗕𝗢𝗧 𝗥𝗔𝗜𝗗 𝗦𝗬𝗦𝗧𝗘𝗠 \n🎭 ═══════════════════════════════════════ 🎭"

# Updated Hindi RAID Texts with multiple lists
HINDI_RAID_LIST1 = [
    "NABE RANDIKE BACHHE AUKAT NHI HETO APNI RANDI MAAKO LEKE AAYA MATH KAR HAHAHAHA KIDZ MADARCHOD TERI MAAKO CHOD CHODKE TERR LIYE BHAI DEDIYA",
    "MAA KAA BJSODAAA MADARXHODDDz TERI MARI HUUI MAAA KAA BHSODAAAz-TERIIIIII BEHENNNN KO CHODDDUUUU MADARXHODDDDz NIKAL MADARCHODz RANDI KE BACHEz TERA MAA MERI FANz TERI SEXY BAHEN KI CHUT",
    "BETE TU BAAP SE LEGA PANGA TERI MAAA KO CHOD DUNGA KARKE NANGA 💦💋",
    "CHAL BETA TUJHE MAAF KIA 🤣 ABB APNI GF KO BHEJ",
    "NSHARAM KAR TERI BEHEN KA BHOSDA KITNA GAALIAWAYEGA APNI MAAA BEHEN KE UPER NABE RANDIKE BACHHE AUKAT NHI HETO APNI RANDI MAAKO LEKE AAYA MATH KAR HAHAHAHA",
    "TERE BEHEN K CHUT ME CHAKU DAAL KAR CHUT KA KHOON KAR DUGAuF TERI VAHEEN NHI HAI KYA? 9 MAHINE RUK SAGI VAHEEN DETA HU 🤣🤣🤩uC TERI MAA K BHOSDE ME AEROPLANEPARK KARKE UDAAN BHAR DUGA ✈️🛫uV TERI MAA KI CHUT ME SUTLI BOMB FOD DUNGA TERI MAA KI JHAATE JAL KE KHAAK HO JAYEGI💣",
    "TERI MAA KA NAYA RANDI KHANA KHOLUNGA CHINTA MAT KAR 👊🤣🤣😳",
    "TERA BAAP HU BHOSDIKE TERI MAA KO RANDI KHANE PE CHUDWA KE US PAISE KI DAARU PEETA HU 🍷🤩🔥",
]

HINDI_RAID_LIST2 = [
    "TERI MAA KO CHODUNGA.",
    "BHAG BE RANDI KE.",
    "TERI BEHEN KO BHI CHHODUNGA.",
    "BHOSDIKE.",
    "RANDI KE PILLE.",
    "CHUTIYA.",
    "TERI MAA BEHEN EK KAR DUNGA.",
    "MUH MEIN LE MADARCHOD.",
    "DALLA HAI TU.",
    "RAPCHOD.",
    "LAND KA KIRAYEDAR.",
    "SPEED PAKAD BE.",
    "GANDU.",
    "TERA KHANDAN GB ROAD KA.",
    "CHAKKE KI AULAD.",
    "BAP SE LADEGA?",
    "TERI MAA RANDI.",
    "🤬 Oye circuit ke reject version!",
    "😡 Tere jaise logon ke wajah se WiFi password badalte hain!",
    "👎 Tera sense of humor Windows error jaisa hai!",
    "TERI BAHEN KI CHUT MEI APNA BADA SA LODA GHUSSA DUNGAA KALLAAP KE MAR JAYEGI 🤩😳😳🔥",
    "TERI MUMMY KI CHUT MEI PURI KI PURI KINGFISHER KI BOTTEL DAL KE TOD DUNGA ANDER HI 😱😂🤩",
    "TERI MAA KO ITNA CHODUNGA KI SAPNE MEI BHI MERI CHUDAI YAAD KAREGI RANDI 🥳😍👊💥",
    "TERI MUMMY AUR BAHEN KO DAUDA DAUDA NE CHODUNGA UNKE NO BOLNE PE BHI LAND GHUSA DUNGA ANDER TAK 😎😎🤣🔥",
    "TERI MUMMY KI CHUT KO ONLINE OLX PE BECHUNGA AUR PAISE SETERI BAHEN KA KOTHA KHOL DUNGA 😎🤩😝😍",
    "TERI MAA KE BHOSDA ITNA CHODUNGA KI TU CAH KE BHI WO MAST CHUDAI SE DUR NHI JA PAYEGAA 😏😏🤩😍",
    "TERI BE RANDI KI AULAAD TU APNI BAHEN SE SEEKH KUCH KAISE GAAND MARWATE HAI😏🤬🔥💥",
    "TERI MAA KA YAAR HU MEI AUR TERI BAHEN KA PYAAR HU MEI AJA MERA LAND CHOOS LE 🤩🤣💥",
    "TERI BEHN KI CHUT ME KELE KE CHILKE 🤤🤤",
    "TERI MAA KI CHUT ME SUTLI BOMB FOD DUNGA TERI MAA KI JHAATE JAL KE KHAAK HO JAYEGI💣💋"
]

HINDI_RAID_LIST3 = [
    "TᏒᎥᎥᎥᎥᎥᎥᎥᎥᎥ mᎪᎪᎪᎪᎪ ᏦᎥᎥᎥᎥᎥᎥ xhuҬҬҬҬҬҬҬ ᎶᎪᏒᎪᎪm hᎪᎪᎪᎥ ᏒᎪᏁᎠᎥ 🤣😂︵‿︵‿︵‿︵‿︵‿█▄▄ ███ █▄▄♥️╣[-_-]╠♥️👅👅",
    "MADARCHOD.",
    "BENCHOD.",
    "DAFAN HOJA RANDI KE BACCHE.",
    "TU CHAKKA HAI.",
    "TERI MAA KO CHODUNGA.",
    "BHAG BE RANDI KE.",
    "TERI BEHEN KO BHI CHHODUNGA.",
    "BHOSDIKE.",
    "RANDI KE PILLE.",
    "CHUTIYA.",
    "TERI MAA BEHEN EK KAR DUNGA.",
    "MUH MEIN LE MADARCHOD.",
    "DALLA HAI TU.",
    "RAPCHOD.",
    "LAND KA KIRAYEDAR.",
    "SPEED PAKAD BE.",
    "GANDU.",
    "TERA KHANDAN GB ROAD KA.",
    "CHAKKE KI AULAD.",
    "BAP SE LADEGA?",
    "TERI MAA RANDI.",
    "🤬 Oye circuit ke reject version!",
    "😡 Tere jaise logon ke wajah se WiFi password badalte hain!",
    "👎 Tera sense of humor Windows error jaisa hai!",
    "GALI GALI NE SHOR HE TERI MAA RANDI CHOR HE 💋💋💦",
    "TERI MAA KI CHUT ME SUTLI BOMB FOD DUNGA TERI MAA KI JHAATE JAL KE KHAAK HO JAYEGI💣💋",
    "TERI MAA KI GAAND ME SARIYA DAAL DUNGA MADARCHOD USI SARIYE PR TANG KE BACHE PAIDA HONGE 😱😱",
    "TERI MUMMY KI FANTASY HU LAWDE, TU APNI BHEN KO SMBHAAL 😈😈",
    "ERI MAA KI GAAND ME SARIYA DAAL DUNGA MADARCHOD USI SARIYE PR TANG KE BACHE PAIDA HONGE 😱😱",
    "TERI MAA KE GAAND MEI JHAADU DAL KE MOR 🦚 BANA DUNGAA 🤩🥵😱",
]

# Combine all Hindi raid lists
HINDI_RAID = [random.choice(HINDI_RAID_LIST1 + HINDI_RAID_LIST2 + HINDI_RAID_LIST3)]

ENGLISH_RAID = ["{emoji} 𝐘ᴏ𝐔 𝐀ʀ𝐄 𝐁ᴏ𝐑ɴ 𝐅ʀ𝐎ᴍ 𝐀 𝐋ᴏᴏ𝐒ᴇ 𝐕ᴀ𝐆ɪɴ𝐀💔 {emoji}"]
FLIRTHIN_RAID = ["{emoji} 🦋 ᴍᴇʀɪ 𝐃𝐔𝐍𝐈𝐘𝐀 ᴛᴜᴍ sᴇ sʜᴜʀᴜ ᴛᴜᴍ ᴘᴇ ᴋʜᴀᴛᴀᴍ 💘 🎀 🍭 {emoji}"]
FLIRTENG_RAID = ["{emoji} 𝙄 ᴅᴏꪀ'𝓽   𝙣ꫀꫀᴅ tᖾꫀ 𝙬ᖾꪮꪶꫀ 𝙬ꪮ𝙍ꪶᴅ,  𝙟ꪊ𝓼t  tᖾꫀ  𝙘ꪮ𝙍ꪀꫀ𝙍  𝙬ᖾꫀ𝙍ꫀ  𝙮ꪮꪊ ᴀ𝙍ꫀ.🎀 {emoji}"]

# Rotating emojis
ROTATING_EMOJIS = itertools.cycle([
    "❤️","🧡","💛","💚","💙","💜","🖤","🤍","🤎",
    "💔","❤️‍🔥","❤️‍🩹","❣️","💕","💞","💓","💗",
    "💖","💘","💝","💟","♥","🩷","🩵","🩶",
    "😽","😻","💋","🙌","🙀","🤭","😍","🥰","😘",
    "😊","🤗","🫶","🫣","🫠","🥹","🤌","🫨","🙈",
    "🐣","🦋","🕊","🍁","🍄","🌷","🌹","🥀",
    "🌻","🌼","🌸","🌺","🍃",
    "🌎","🌍","🌏","🌕","🌖","🌗","🌘","🌑",
    "🌒","🌓","🌔","🌚","🌝","🌞","🌛","🌜",
    "🌙","🪐","💫","⭐","🌟","✨",
    "🧁","🍰","🎂","🍮","🍭","🍬","🍫","🍩",
    "🍿","🍻","🥂","🍷","🍹","🧉","🧃","🥤",
    "🧋","🍡","🍧","🍨","🍦","🥧",
    "💎","🧿","🧸","🎁","🎈","🎀","🪄","💌"
])

# Safe delays for bot operations
SAFE_ADD_DELAY = 5
SAFE_PROMOTE_DELAY = 4
SAFE_DEMOTE_DELAY = 4

# ==================== STATE VARIABLES ====================
active_raids = {"users": {}, "stats": {}, "start_time": {}, "raid_type": {}}
active_triple_raids = {"users": {}, "stats": {}, "start_time": {}, "raid_type": {}}
spam_tasks = {}
spam_stats = {'total_sent': 0, 'completed': 0}
spam_delay = 0.05
cancellation_flags = {}
admin_only_chats = {}
pm_delete_enabled = False
afk_users = {}
afk_mentions = {}
afk_stats = {}

# Bot list state
bots_state = {"bots_list": []}

# Initialize start time for uptime
START_TIME = datetime.now()

# ==================== BOT LIST MANAGER ====================
def load_bot_list():
    global bots_state
    try:
        if BOT_LIST_FILE.exists():
            with open(BOT_LIST_FILE, 'r') as f:
                data = json.load(f)
                bots_state["bots_list"] = data.get("bots_list", [])
        if not bots_state["bots_list"]:
            bots_state["bots_list"] = [b.lstrip('@') for b in BOTS]
            save_bot_list()
    except:
        pass

def save_bot_list():
    try:
        with open(BOT_LIST_FILE, 'w') as f:
            json.dump({"bots_list": bots_state["bots_list"]}, f)
    except:
        pass

# ==================== PM ASSISTANT ====================
class PersonalAssistant:
    def __init__(self):
        self.data = {
            "config": {"alive_name": "𓆩𝐒𝚄𝙺𝚄𝙽𝐀☘️", "assistant_name": "𓆩𝐒𝚄𝙺𝚄𝙽𝐀☘️ USERBOT", "pmpermit_pic": DEFAULT_PMPERMIT_PIC, "use_pic": True, "max_warnings": 5},
            "users": {}, "warnings": {}, "approved_users": [], "user_states": {},
        }
        self._load()

    def _load(self):
        try:
            if ASSISTANT_DB_FILE.exists():
                with open(ASSISTANT_DB_FILE, "r") as f:
                    self.data.update(json.load(f))
        except:
            pass

    def _save(self):
        try:
            with open(ASSISTANT_DB_FILE, "w") as f:
                json.dump(self.data, f, indent=2)
        except:
            pass

    async def send_message(self, event, mtype, **kwargs):
        try:
            target = await event.get_sender()
        except:
            target = event.chat_id
        cfg = self.data["config"]
        texts = {
            "introduction": [f"👋 Hi! I'm {cfg['assistant_name']}, {cfg['alive_name']}'s assistant.\nType 'ok' to continue."],
            "acknowledgment": [f"👍 Thanks! I'll notify {cfg['alive_name']}."],
            "warning": [f"⚠️ Warning {{warn_count}}/{{max_warnings}}\nPlease wait for approval."],
            "approved": ["✅ You are now approved!"],
            "disapproved": ["❌ Your approval has been revoked."],
            "blocked": ["🚫 You have been blocked."],
        }
        msg = random.choice(texts.get(mtype, [])).format(**kwargs)
        if mtype == "introduction" and cfg.get("use_pic"):
            try:
                await event.client.send_file(target, cfg["pmpermit_pic"], caption=msg)
            except:
                await event.reply(msg)
        else:
            await event.reply(msg)

    async def handle_message(self, event):
        if not event.is_private:
            return
        sender = await event.get_sender()
        uid = str(sender.id)
        if sender.bot or uid in self.data["approved_users"]:
            return
        text = (event.message.text or "").lower()
        if uid not in self.data["users"]:
            self.data["users"][uid] = {"name": sender.first_name, "first_seen": datetime.now().isoformat()}
            self.data["user_states"][uid] = "introduced"
            self.data["warnings"][uid] = 0
            await self.send_message(event, "introduction")
            self._save()
            return
        if self.data["user_states"].get(uid) == "introduced" and text in ("ok", "okay"):
            self.data["user_states"][uid] = "acknowledged"
            await self.send_message(event, "acknowledgment")
            self._save()
            return
        self.data["warnings"][uid] = self.data["warnings"].get(uid, 0) + 1
        if self.data["warnings"][uid] >= self.data["config"]["max_warnings"]:
            await self.send_message(event, "blocked")
            await event.client(BlockRequest(int(uid)))
            self._save()
            return
        await self.send_message(event, "warning", warn_count=self.data["warnings"][uid], max_warnings=self.data["config"]["max_warnings"])
        self._save()

assistant = PersonalAssistant()

# ==================== HELPER FUNCTIONS ====================
def readable_time(seconds):
    if seconds < 60:
        return f"{seconds}s"
    elif seconds < 3600:
        return f"{seconds//60}m {seconds%60}s"
    elif seconds < 86400:
        return f"{seconds//3600}h {(seconds%3600)//60}m"
    else:
        return f"{seconds//86400}d {(seconds%86400)//3600}h"

async def is_user_admin(client, chat_id, user_id):
    try:
        async for admin in client.iter_participants(chat_id, filter=ChannelParticipantsAdmins):
            if admin.id == user_id:
                return True
        return False
    except:
        return False

async def delete_after(event, delay=2.0):
    await asyncio.sleep(delay)
    try:
        await event.delete()
    except:
        pass

async def safe_edit(msg, text):
    try:
        await msg.edit(text)
    except MessageNotModifiedError:
        pass

async def edit_or_reply(event, text):
    """Try to edit the message; if that fails, send a reply"""
    try:
        return await event.edit(text)
    except Exception:
        return await event.reply(text)

# ==================== STATE MANAGER ====================
def load_admin_only():
    global admin_only_chats
    try:
        if ADMIN_ONLY_FILE.exists():
            with open(ADMIN_ONLY_FILE, 'r') as f:
                admin_only_chats = {int(k): v for k, v in json.load(f).items()}
    except:
        pass

def save_admin_only():
    try:
        with open(ADMIN_ONLY_FILE, 'w') as f:
            json.dump({str(k): v for k, v in admin_only_chats.items()}, f)
    except:
        pass

def load_pm_delete():
    global pm_delete_enabled
    try:
        if PM_DELETE_FILE.exists():
            with open(PM_DELETE_FILE, 'r') as f:
                pm_delete_enabled = json.load(f).get("enabled", False)
    except:
        pass

def save_pm_delete():
    try:
        with open(PM_DELETE_FILE, 'w') as f:
            json.dump({"enabled": pm_delete_enabled}, f)
    except:
        pass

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
                    else:
                        self.safe_users = set(data)
        except:
            pass
        try:
            if AUTO_DELETE_FILE.exists():
                with open(AUTO_DELETE_FILE, "r") as f:
                    self.auto_delete_chats = {int(k): v for k, v in json.load(f).items()}
        except:
            pass
        try:
            if DELETE_USERS_FILE.exists():
                with open(DELETE_USERS_FILE, "r") as f:
                    data = json.load(f)
                    self.delete_target_users = {int(k): set(v.get("user_ids", [])) for k, v in data.items()}
                    self.delete_target_usernames = {int(k): set(v.get("usernames", [])) for k, v in data.items()}
        except:
            pass
        try:
            if AFK_USERS_FILE.exists():
                with open(AFK_USERS_FILE, 'r') as f:
                    for uid, d in json.load(f).items():
                        afk_users[int(uid)] = d
        except:
            pass
        try:
            if AFK_STATS_FILE.exists():
                with open(AFK_STATS_FILE, 'r') as f:
                    afk_stats.update({int(k): v for k, v in json.load(f).items()})
        except:
            pass
        load_admin_only()
        load_pm_delete()
    
    def save_safe_users(self):
        try:
            with open(SAFE_USERS_FILE, "w") as f:
                json.dump({"user_ids": list(self.safe_users), "usernames": self.safe_usernames}, f)
        except:
            pass
    
    def save_auto_delete(self):
        try:
            with open(AUTO_DELETE_FILE, "w") as f:
                json.dump(self.auto_delete_chats, f)
        except:
            pass
    
    def save_delete_targets(self):
        try:
            data = {}
            for chat_id in self.delete_target_users:
                data[str(chat_id)] = {
                    "user_ids": list(self.delete_target_users.get(chat_id, set())),
                    "usernames": list(self.delete_target_usernames.get(chat_id, set()))
                }
            with open(DELETE_USERS_FILE, "w") as f:
                json.dump(data, f)
        except:
            pass
    
    def add_safe_user(self, user_id: int, username: str = None):
        self.safe_users.add(user_id)
        if username:
            self.safe_usernames[username.lower()] = user_id
        self.save_safe_users()
    
    def is_user_safe(self, user_id: int, username: str = None) -> bool:
        if user_id in self.safe_users:
            return True
        if username and username.lower() in self.safe_usernames:
            return True
        return False
    
    def add_delete_target(self, chat_id: int, user_id: int, username: str = None):
        if chat_id not in self.delete_target_users:
            self.delete_target_users[chat_id] = set()
        if chat_id not in self.delete_target_usernames:
            self.delete_target_usernames[chat_id] = set()
        self.delete_target_users[chat_id].add(user_id)
        if username:
            self.delete_target_usernames[chat_id].add(username.lower())
        self.save_delete_targets()
    
    def should_delete_user(self, chat_id: int, user_id: int, username: str = None) -> bool:
        if chat_id not in self.delete_target_users:
            return False
        if user_id in self.delete_target_users[chat_id]:
            return True
        if username and chat_id in self.delete_target_usernames:
            if username.lower() in self.delete_target_usernames[chat_id]:
                return True
        return False

state = BotState()

# Initialize client
client = TelegramClient('sukuna_bot_manager', API_ID, API_HASH)  # Changed from eonix_bot_manager to sukuna_bot_manager

# Load bot list
load_bot_list()

# ==================== GAME COMMANDS ====================

@client.on(events.NewMessage(pattern=r"\.dice", outgoing=True))
async def dice(event):
    number = random.randint(1, 6)
    dice_emojis = ["🎲1", "🎲2", "🎲3", "🎲4", "🎲5", "🎲6"]
    await event.reply(f"🎲 {dice_emojis[number-1]} ({number})")

@client.on(events.NewMessage(pattern=r"\.coin", outgoing=True))
async def coin(event):
    coins = ["Heads", "Tails"]
    coin_emoji = "🪙"
    result = random.choice(coins)
    await event.reply(f"{coin_emoji} Coin landed on: **{result}**!")

@client.on(events.NewMessage(pattern=r"\.decide", outgoing=True))
async def decide(event):
    decisions = ["Yes", "No", "Maybe", "Definitely", "Never"]
    await event.reply(f"❓ **{random.choice(decisions)}**")

@client.on(events.NewMessage(pattern=r"\.xogame$", outgoing=True))
async def xogame(event):
    try:
        bot_username = "@xobot"
        query = "play"
        result = await event.client.inline_query(bot_username, query)
        await result[0].click(event.chat_id)
        await event.delete()
    except Exception as e:
        await event.reply(f"❌ **Error:** `{str(e)}`")

# ==================== ANIMATION COMMANDS ====================

@client.on(events.NewMessage(pattern=r"^\.animate\s+([\s\S]+)$", outgoing=True))
async def animate_text(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.reply("❗️ Usage: `.animate <text>`")
    msg = await event.reply("⏳")
    for i in range(1, len(text) + 1):
        new = text[:i]
        try:
            await msg.edit(new)
        except MessageNotModifiedError:
            pass
        await asyncio.sleep(0.05 + random.random() * 0.1)
    await asyncio.sleep(0.5)

@client.on(events.NewMessage(pattern=r"^\.spinner(?:\s+(\d+))?$", outgoing=True))
async def spinner(event):
    sec = event.pattern_match.group(1)
    total = int(sec) if sec and sec.isdigit() else 5
    frames = ["|", "/", "—", "\\"]
    msg = await event.reply("⏳ Starting spinner…")
    start = asyncio.get_event_loop().time()
    idx = 0
    while asyncio.get_event_loop().time() - start < total:
        frame = frames[idx % len(frames)]
        try:
            await msg.edit(f"{frame} spinning…")
        except MessageNotModifiedError:
            pass
        idx += 1
        await asyncio.sleep(0.2)
    await msg.edit("✅ Done!")

@client.on(events.NewMessage(pattern=r"^\.loveu$", outgoing=True))
async def loveu(event):
    hearts = ["❤️", "🧡", "💛", "💚", "💙", "💜", "🖤", "💖", "💗", "💓", "🤍", "🤎", "💔", "❤‍🔥", "❤‍🩹", "❣️", "💕", "💞", "💘", "💝", "💟"]
    msg = await event.reply(hearts[0])
    for i in range(len(hearts) * 3):
        await safe_edit(msg, hearts[i % len(hearts)])
        await asyncio.sleep(0.3)
    await safe_edit(msg, "I ❤️ U")

@client.on(events.NewMessage(pattern=r"^\.matrix(?:\s+(\d+))?$", outgoing=True))
async def matrix(event):
    sec = event.pattern_match.group(1)
    total = int(sec) if sec and sec.isdigit() else 5
    width, height = 20, 6
    msg = await event.reply("Loading Matrix…")
    start = time.time()
    while time.time() - start < total:
        frame = ""
        for _ in range(height):
            line = "".join(random.choice(["0", "1", " "]) for _ in range(width))
            frame += line + "\n"
        await safe_edit(msg, f"```{frame}```")
        await asyncio.sleep(0.5)
    await safe_edit(msg, "🔚 Matrix end")

@client.on(events.NewMessage(pattern=r"^\.hearts\s+([\s\S]+)$", outgoing=True))
async def hearts(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.reply("❗️ Usage: `.hearts <text>`")
    msg = await event.reply(f"💖 {text} 💖")
    frames = [
        f"💘 {text} 💘",
        f"💕 {text} 💕",
        f"💞 {text} 💞",
        f"💓 {text} 💓",
    ]
    for i in range(len(frames) * 2):
        await safe_edit(msg, frames[i % len(frames)])
        await asyncio.sleep(0.6)
    await safe_edit(msg, f"💖 {text} 💖")

@client.on(events.NewMessage(pattern=r"^\.countdown\s+(\d+)$", outgoing=True))
async def countdown(event):
    start_n = int(event.pattern_match.group(1))
    msg = await event.reply(str(start_n))
    for n in range(start_n - 1, -1, -1):
        await asyncio.sleep(1.0)
        await safe_edit(msg, str(n))
    await asyncio.sleep(0.5)
    await safe_edit(msg, "🎉 Boom!")

@client.on(events.NewMessage(pattern=r"^\.wave\s+([\s\S]+)$", outgoing=True))
async def wave(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.reply("❗️ Usage: `.wave <text>`")
    msg = await event.reply(text)
    width = len(text) + 4
    direction = 1
    pos = 0
    for _ in range(width * 2):
        gap = " " * pos
        await safe_edit(msg, gap + text)
        if pos == width or pos == 0:
            direction *= -1
        pos += direction
        await asyncio.sleep(0.1)
    await safe_edit(msg, text)

# ==================== MORE ANIMATION COMMANDS ====================

@client.on(events.NewMessage(pattern=r"^\.mind$", outgoing=True))
async def mind(event):
    if event.fwd_from:
        return
    animation_interval = 1
    animation_ttl = range(10)
    event = await edit_or_reply(event, "🧠 Processing...")
    animation_chars = [
        "🧠 MIND RESET ➡️ 🚀\n\n🧠   <(•_•)> 💨",
        "🧠 MIND RESET ➡️ 🚀\n\n🧠 <(•_•)>   💨",
        "🧠 MIND RESET ➡️ 🚀\n\n🧠<(•_•)>     💨",
        "🧠 MIND RESET ➡️ 🚀\n\n(> •_•)>🧠     💨",
        "🧠 MIND RESET ➡️ 🚀\n\n  (> •_•)>🧠   💨",
        "🧠 MIND RESET ➡️ 🚀\n\n    (> •_•)>🧠 💨",
        "🧠 MIND RESET ➡️ 🚀\n\n      (> •_•)>🧠",
        "🧠 MIND RESET ➡️ 🚀\n\n        (> •_•)>",
        "🧠 MIND RESET ➡️ 🚀\n\n         <(•_•)>",
        "🧠 MIND CLEARED! ✨\n\n**(°o°)** Ready to rock!"
    ]
    for i in animation_ttl:
        await asyncio.sleep(animation_interval)
        await event.edit(animation_chars[i % 10])

@client.on(events.NewMessage(pattern=r"^\.explode$", outgoing=True))
async def explode(event):
    if event.fwd_from:
        return
    event = await edit_or_reply(event, "💥 Preparing explosion...")
    await event.edit("⬛⬛⬛⬛\n⬛⬛⬛⬛\n⬛⬛⬛⬛\n⬛⬛⬛⬛")
    await asyncio.sleep(0.5)
    await event.edit("💣⬛⬛⬛\n⬛⬛⬛⬛\n⬛⬛⬛⬛\n⬛⬛⬛⬛")
    await asyncio.sleep(0.5)
    await event.edit("⬛⬛⬛⬛\n⬛💣⬛⬛\n⬛⬛⬛⬛\n⬛⬛⬛⬛")
    await asyncio.sleep(0.5)
    await event.edit("⬛⬛⬛⬛\n⬛⬛⬛⬛\n⬛⬛💣⬛\n⬛⬛⬛⬛")
    await asyncio.sleep(0.5)
    await event.edit("⬛⬛⬛⬛\n⬛⬛⬛⬛\n⬛⬛⬛⬛\n⬛⬛⬛💣")
    await asyncio.sleep(0.5)
    await event.edit("⬛⬛⬛⬛\n⬛⬛⬛⬛\n⬛⬛⬛⬛\n💥💥💥💥")
    await asyncio.sleep(1)
    await event.edit("💥💥💥💥\n💥🔥🔥💥\n💥🔥🔥💥\n💥💥💥💥")
    await asyncio.sleep(0.5)
    await event.edit("💥 **BOOM!** Everything's gone! 😎")

@client.on(events.NewMessage(pattern=r"^\.dial$", outgoing=True))
async def dial(event):
    if event.fwd_from:
        return
    animation_interval = 2
    animation_ttl = range(10)
    event = await edit_or_reply(event, "📞 Dialing a VIP...")
    animation_chars = [
        "`Connecting to Secret Network...`",
        "`Call Initiated.`",
        "`VIP: Who's this?`",
        f"`Me: Yo, it's {DEFAULTUSER}!`",
        "`VIP: Authentication in progress...`",
        "`Call Secured at +91-SECRET-NO`",
        f"`Me: Hey, what's good?`",
        f"`VIP: Yo, {DEFAULTUSER}! Been ages!`",
        "`VIP: Gotta run, catch ya later!`",
        "`Call Ended. Stay cool! 😎`"
    ]
    for i in animation_ttl:
        await asyncio.sleep(animation_interval)
        await event.edit(animation_chars[i % 10])

@client.on(events.NewMessage(pattern=r"^\.zap$", outgoing=True))
async def zap(event):
    if event.fwd_from:
        return
    if not event.reply_to_msg_id:
        await edit_or_reply(event, "⚡ Reply to a user to zap them!")
        return
    reply_message = await event.get_reply_message()
    replied_user = await event.client(GetFullUserRequest(reply_message.sender_id))
    firstname = replied_user.user.first_name or "Unknown"
    animation_interval = 1
    animation_ttl = range(8)
    await edit_or_reply(event, f"⚡ Zapping {firstname}...")
    animation_chars = [
        "⚡ ZAP! ⚡",
        "🔫===>",
        "🔫=====>",
        "🔫=======>",
        "🔫========>",
        "🔫=========>",
        "🔥 ZAPPED! 🔥",
        f"💥 {firstname} is toast! 😜"
    ]
    for i in animation_ttl:
        await asyncio.sleep(animation_interval)
        await event.edit(animation_chars[i % 8])

@client.on(events.NewMessage(pattern=r"^\.huh$", outgoing=True))
async def huh(event):
    if event.fwd_from:
        return
    animation_interval = 0.7
    animation_ttl = range(5)
    event = await edit_or_reply(event, "🤔 Huh?")
    animation_chars = [
        "🤔 What's that?",
        "🤔 What's going on?",
        "🤔 What's the deal?",
        "🤔 What's up, fam?",
        "😵 Totally lost! 🤷‍♂️"
    ]
    for i in animation_ttl:
        await asyncio.sleep(animation_interval)
        await event.edit(animation_chars[i % 5])

@client.on(events.NewMessage(pattern=r"^\.pingpong$", outgoing=True))
async def pingpong(event):
    if event.fwd_from:
        return
    animation_interval = 0.3
    animation_ttl = range(12)
    event = await edit_or_reply(event, "🏓 Ping pong!")
    animation_chars = [
        "⬛⬛⬛⬛⬛\n⬛🏓⬛⬛⬛\n⬛⬛⬛⬛⬛",
        "⬛⬛⬛⬛⬛\n⬛⬛🏓⬛⬛\n⬛⬛⬛⬛⬛",
        "⬛⬛⬛⬛⬛\n⬛⬛⬛🏓⬛\n⬛⬛⬛⬛⬛",
        "⬛⬛⬛⬛⬛\n⬛⬛⬛⬛🏓\n⬛⬛⬛⬛⬛",
        "⬛⬛⬛⬛🏓\n⬛⬛⬛⬛⬛\n⬛⬛⬛⬛⬛",
        "⬛⬛⬛🏓⬛\n⬛⬛⬛⬛⬛\n⬛⬛⬛⬛⬛",
        "⬛⬛🏓⬛⬛\n⬛⬛⬛⬛⬛\n⬛⬛⬛⬛⬛",
        "⬛🏓⬛⬛⬛\n⬛⬛⬛⬛⬛\n⬛⬛⬛⬛⬛",
        "🏓⬛⬛⬛⬛\n⬛⬛⬛⬛⬛\n⬛⬛⬛⬛⬛",
        "⬛⬛⬛⬛⬛\n🏓⬛⬛⬛⬛\n⬛⬛⬛⬛⬛",
        "⬛⬛⬛⬛⬛\n⬛⬛⬛⬛🏓\n⬛⬛⬛⬛⬛",
        "🏓 **PONG!** 🏓"
    ]
    for i in animation_ttl:
        await asyncio.sleep(animation_interval)
        await event.edit(animation_chars[i % 12])

@client.on(events.NewMessage(pattern=r"^\.spiral$", outgoing=True))
async def spiral(event):
    if event.fwd_from:
        return
    animation_interval = 0.4
    animation_ttl = range(10)
    event = await edit_or_reply(event, "🌀 Spiraling...")
    animation_chars = [
        "⬛⬜⬛⬜⬛\n⬜⬛⬜⬛⬜\n⬛⬜⬛⬜⬛\n⬜⬛⬜⬛⬜\n⬛⬜⬛⬜⬛",
        "⬜⬛⬜⬛⬜\n⬛⬜⬛⬜⬛\n⬜⬛⬜⬛⬜\n⬛⬜⬛⬜⬛\n⬜⬛⬜⬛⬜",
        "⬛⬜⬛⬜⬛\n⬜⬛⬜⬛⬜\n⬛⬜⬛⬜⬛\n⬜⬛⬜⬛⬜\n⬛⬜⬛⬜⬛",
        "⬜⬛⬜⬛⬜\n⬛⬜⬛⬜⬛\n⬜⬛⬜⬛⬜\n⬛⬜⬛⬜⬛\n⬜⬛⬜⬛⬜",
        "⬛⬜⬛⬜⬛\n⬜⬛⬜⬛⬜\n⬛⬜⬛⬜⬛\n⬜⬛⬜⬛⬜\n⬛⬜⬛⬜⬛",
        "⬜⬛⬜⬛⬜\n⬛⬜⬛⬜⬛\n⬜⬛⬜⬛⬜\n⬛⬜⬛⬜⬛\n⬜⬛⬜⬛⬜",
        "⬛⬜⬛⬜⬛\n⬜⬛⬜⬛⬜\n⬛⬜⬛⬜⬛\n⬜⬛⬜⬛⬜\n⬛⬜⬛⬜⬛",
        "⬜⬛⬜⬛⬜\n⬛⬜⬛⬜⬛\n⬜⬛⬜⬛⬜\n⬛⬜⬛⬜⬛\n⬜⬛⬜⬛⬜",
        "🌀 Hypnotized! 😵",
        "🌀 **SPINNING AWAY!** 🚀"
    ]
    for i in animation_ttl:
        await asyncio.sleep(animation_interval)
        await event.edit(animation_chars[i % 10])

@client.on(events.NewMessage(pattern=r"^\.sweets$", outgoing=True))
async def sweets(event):
    if event.fwd_from:
        return
    event = await edit_or_reply(event, "🍬 Sweetening things up...")
    deq = deque(list("🍬🍭🍫🧁🍰🎂🍪🍩🍧🍦"))
    for _ in range(50):
        await asyncio.sleep(0.3)
        await event.edit("".join(deq))
        deq.rotate(1)
    await event.edit("🍬 Sweet overload! 😋")

@client.on(events.NewMessage(pattern=r"^\.badass$", outgoing=True))
async def badass(event):
    if event.fwd_from:
        return
    event = await edit_or_reply(event, "😎 Getting ready...")
    await event.edit("YO")
    await asyncio.sleep(0.3)
    await event.edit("YO, I'M")
    await asyncio.sleep(0.3)
    await event.edit("YO, I'M THE")
    await asyncio.sleep(0.3)
    await event.edit("YO, I'M THE BOSS")
    await asyncio.sleep(0.3)
    await event.edit("YO, I'M THE BOSS HERE")
    await asyncio.sleep(0.3)
    await event.edit(f"😎 {DEFAULTUSER} IS THE BOSS! 🔥")

@client.on(events.NewMessage(pattern=r"^\.charge$", outgoing=True))
async def charge(event):
    if event.fwd_from:
        return
    event = await edit_or_reply(event, "🔋 Charging...")
    txt = "🔋 Quantum Charger Activated...\nDevice: 𓆩𝐒𝚄𝙺𝚄𝙽𝐀Bot Phone\nBattery: "
    percentage = 0
    for _ in range(5):
        await event.edit(txt + f"{percentage}%")
        percentage += 20
        await asyncio.sleep(1)
    await event.edit("🔋 Quantum Charger Done!\nDevice: 𓆩𝐒𝚄𝙺𝚄𝙽𝐀Bot Phone\nBattery: 100% ⚡")

# ==================== TOOLS COMMANDS ====================

@client.on(events.NewMessage(pattern=r"\.id", outgoing=True))
async def get_id(event):
    if event.is_reply:
        msg = await event.get_reply_message()
        user_id = msg.sender_id
        chat_id = event.chat_id
        await event.reply(f"🆔 **User ID:** `{user_id}`\n💬 **Chat ID:** `{chat_id}`")
    else:
        await event.reply(f"💬 **Chat ID:** `{event.chat_id}`")

@client.on(events.NewMessage(pattern=r"\.dc", outgoing=True))
async def dc(event):
    if event.is_reply:
        msg = await event.get_reply_message()
        user = await event.client.get_entity(msg.sender_id)
    else:
        user = await event.client.get_me()
    dc_id = user.photo.dc_id if hasattr(user, 'photo') and user.photo else "No profile photo"
    await event.reply(f"📡 **DC ID:** `{dc_id}`")

# ==================== GOOGLE SEARCH COMMAND ====================

@client.on(events.NewMessage(outgoing=True, pattern=r'\.google\s+(.+)'))
async def google_search_cmd(event):
    """Search Google and return results"""
    query = event.pattern_match.group(1).strip()
    
    if not query:
        return await event.reply("❌ Usage: `.google <search query>`")
    
    status = await event.reply(f"🔍 Searching Google for: `{query}`...")
    
    if not GOOGLE_SEARCH_AVAILABLE:
        await status.edit("❌ **Google Search library not installed!**\n\nInstall with: `pip install google`")
        return
    
    try:
        search_results = []
        for url in search(query, num_results=5):
            search_results.append(url)
        
        if not search_results:
            await status.edit(f"❌ No results found for: `{query}`")
            return
        
        result_text = f"🔎 **Google Search Results for:** `{query}`\n\n"
        for i, url in enumerate(search_results, 1):
            result_text += f"{i}. {url}\n"
        
        result_text += f"\n📊 Found {len(search_results)} results"
        
        await status.edit(result_text)
        
    except Exception as e:
        await status.edit(f"❌ **Search Error:** `{str(e)[:100]}`")

# ==================== UNSAFE / REMOVE SAFE COMMANDS ====================

@client.on(events.NewMessage(outgoing=True, pattern=r'\.unsafe'))
async def unsafe_cmd(event):
    """Remove user from safe list"""
    args = event.text.strip().split()[1:]
    
    if event.is_reply:
        reply = await event.get_reply_message()
        user_id = reply.sender_id
        username = None
        try:
            sender = await reply.get_sender()
            if hasattr(sender, 'username'):
                username = sender.username
        except:
            pass
        
        if user_id in state.safe_users:
            state.safe_users.discard(user_id)
            state.save_safe_users()
            await event.respond(f"⚠️ User removed from safe list!")
        else:
            await event.respond(f"❌ User was not in safe list!")
        return
    
    if not args:
        return await event.respond(f"🛡️ Usage:\n`.unsafe @username` - Remove user\n`.unsafe` (reply) - Remove replied user\n\nSafe users: {len(state.safe_users)}")
    
    removed_count = 0
    for arg in args:
        username = arg.lstrip('@')
        
        if username.lower() in state.safe_usernames:
            user_id = state.safe_usernames[username.lower()]
            state.safe_users.discard(user_id)
            del state.safe_usernames[username.lower()]
            removed_count += 1
            await event.respond(f"⚠️ Removed @{username} from safe list!")
        else:
            try:
                user = await client.get_entity(username)
                if user.id in state.safe_users:
                    state.safe_users.discard(user.id)
                    if username.lower() in state.safe_usernames:
                        del state.safe_usernames[username.lower()]
                    removed_count += 1
                    await event.respond(f"⚠️ Removed @{username} from safe list!")
                else:
                    await event.respond(f"❌ @{username} was not in safe list!")
            except:
                await event.respond(f"❌ Could not find user: @{username}")
    
    if removed_count > 0:
        state.save_safe_users()
        await event.respond(f"✅ Removed {removed_count} user(s) from safe list!")

@client.on(events.NewMessage(outgoing=True, pattern=r'\.safelist'))
async def safelist_cmd(event):
    """Show all safe users"""
    if not state.safe_users and not state.safe_usernames:
        return await event.respond("📭 **Safe list is empty!**")
    
    msg = "🛡️ **SAFE USERS LIST** 🛡️\n\n"
    
    if state.safe_usernames:
        msg += "**By Username:**\n"
        for username, uid in list(state.safe_usernames.items())[:20]:
            msg += f"• @{username} (`{uid}`)\n"
        msg += "\n"
    
    user_ids = list(state.safe_users - set(state.safe_usernames.values()))
    if user_ids:
        msg += "**By User ID:**\n"
        for uid in user_ids[:20]:
            try:
                user = await client.get_entity(uid)
                name = user.first_name or "Unknown"
                msg += f"• {name} (`{uid}`)\n"
            except:
                msg += f"• User ID: `{uid}`\n"
    
    if len(state.safe_users) > 20:
        msg += f"\n... and {len(state.safe_users) - 20} more"
    
    await event.respond(msg)

@client.on(events.NewMessage(outgoing=True, pattern=r'\.clearsafe'))
async def clearsafe_cmd(event):
    """Clear all safe users"""
    await event.respond("⚠️ **WARNING!** This will remove ALL users from safe list!\n\nType `.yesclearsafe` to confirm or `.no` to cancel.")
    
    @client.on(events.NewMessage(outgoing=True, pattern=r'\.yesclearsafe'))
    async def confirm_clear(event):
        count = len(state.safe_users)
        state.safe_users.clear()
        state.safe_usernames.clear()
        state.save_safe_users()
        await event.respond(f"✅ Cleared {count} user(s) from safe list!")
        client.remove_event_handler(confirm_clear)
    
    @client.on(events.NewMessage(outgoing=True, pattern=r'\.no'))
    async def cancel_clear(event):
        await event.respond("❌ Operation cancelled!")
        client.remove_event_handler(cancel_clear)

# ==================== ADMIN COMMANDS ====================

@client.on(events.NewMessage(outgoing=True, pattern=r'\.ban'))
async def ban_cmd(event):
    """Ban a user from the chat"""
    if not await is_user_admin(client, event.chat_id, event.sender_id):
        return await event.respond("❌ You need to be admin to ban users!")
    
    user = None
    if event.is_reply:
        reply = await event.get_reply_message()
        user = await reply.get_sender()
    else:
        args = event.text.strip().split()
        if len(args) > 1:
            try:
                user = await client.get_entity(args[1])
            except:
                return await event.respond("❌ Could not find user!")
    
    if not user:
        return await event.respond("❌ Reply to a user or provide username to ban!")
    
    if user.id == OWNER_ID or user.id == EONIX_BOT_OWNER:
        return await event.respond("❌ Cannot ban the owner!")
    
    try:
        await client.kick_participant(event.chat_id, user)
        await event.respond(f"✅ Banned {user.first_name or user.username}!")
    except Exception as e:
        await event.respond(f"❌ Error: {str(e)[:100]}")

@client.on(events.NewMessage(outgoing=True, pattern=r'\.unban'))
async def unban_cmd(event):
    """Unban a user from the chat"""
    if not await is_user_admin(client, event.chat_id, event.sender_id):
        return await event.respond("❌ You need to be admin to unban users!")
    
    args = event.text.strip().split()
    if len(args) < 2:
        return await event.respond("❌ Usage: `.unban @username` or `.unban user_id`")
    
    try:
        user = await client.get_entity(args[1])
        await client.edit_permissions(event.chat_id, user, send_messages=True, view_messages=True)
        await event.respond(f"✅ Unbanned {user.first_name or user.username}!")
    except Exception as e:
        await event.respond(f"❌ Error: {str(e)[:100]}")

@client.on(events.NewMessage(outgoing=True, pattern=r'\.kick'))
async def kick_cmd(event):
    """Kick a user from the chat"""
    if not await is_user_admin(client, event.chat_id, event.sender_id):
        return await event.respond("❌ You need to be admin to kick users!")
    
    user = None
    if event.is_reply:
        reply = await event.get_reply_message()
        user = await reply.get_sender()
    else:
        args = event.text.strip().split()
        if len(args) > 1:
            try:
                user = await client.get_entity(args[1])
            except:
                return await event.respond("❌ Could not find user!")
    
    if not user:
        return await event.respond("❌ Reply to a user or provide username to kick!")
    
    if user.id == OWNER_ID or user.id == EONIX_BOT_OWNER:
        return await event.respond("❌ Cannot kick the owner!")
    
    try:
        await client.kick_participant(event.chat_id, user)
        await event.respond(f"👢 Kicked {user.first_name or user.username}!")
    except Exception as e:
        await event.respond(f"❌ Error: {str(e)[:100]}")

@client.on(events.NewMessage(outgoing=True, pattern=r'\.promote'))
async def promote_cmd(event):
    """Promote a user to admin"""
    if not await is_user_admin(client, event.chat_id, event.sender_id):
        return await event.respond("❌ You need to be admin to promote users!")
    
    user = None
    if event.is_reply:
        reply = await event.get_reply_message()
        user = await reply.get_sender()
    else:
        args = event.text.strip().split()
        if len(args) > 1:
            try:
                user = await client.get_entity(args[1])
            except:
                return await event.respond("❌ Could not find user!")
    
    if not user:
        return await event.respond("❌ Reply to a user or provide username to promote!")
    
    rights = ChatAdminRights(
        change_info=True, delete_messages=True, ban_users=True,
        invite_users=True, pin_messages=True, add_admins=False,
        manage_call=True
    )
    
    try:
        await client.edit_admin(event.chat_id, user, rights, rank="Admin")
        await event.respond(f"👑 Promoted {user.first_name or user.username} to admin!")
    except Exception as e:
        await event.respond(f"❌ Error: {str(e)[:100]}")

@client.on(events.NewMessage(outgoing=True, pattern=r'\.demote'))
async def demote_cmd(event):
    """Demote a user from admin"""
    if not await is_user_admin(client, event.chat_id, event.sender_id):
        return await event.respond("❌ You need to be admin to demote users!")
    
    user = None
    if event.is_reply:
        reply = await event.get_reply_message()
        user = await reply.get_sender()
    else:
        args = event.text.strip().split()
        if len(args) > 1:
            try:
                user = await client.get_entity(args[1])
            except:
                return await event.respond("❌ Could not find user!")
    
    if not user:
        return await event.respond("❌ Reply to a user or provide username to demote!")
    
    rights = ChatAdminRights(
        change_info=False, delete_messages=False, ban_users=False,
        invite_users=False, pin_messages=False, add_admins=False,
        manage_call=False
    )
    
    try:
        await client.edit_admin(event.chat_id, user, rights)
        await event.respond(f"📉 Demoted {user.first_name or user.username}!")
    except Exception as e:
        await event.respond(f"❌ Error: {str(e)[:100]}")

@client.on(events.NewMessage(outgoing=True, pattern=r'\.pin'))
async def pin_cmd(event):
    """Pin a message"""
    if not await is_user_admin(client, event.chat_id, event.sender_id):
        return await event.respond("❌ You need to be admin to pin messages!")
    
    if event.is_reply:
        reply = await event.get_reply_message()
        try:
            await client.pin_message(event.chat_id, reply.id)
            await event.respond("📌 Message pinned!")
        except Exception as e:
            await event.respond(f"❌ Error: {str(e)[:100]}")
    else:
        await event.respond("❌ Reply to a message to pin it!")

@client.on(events.NewMessage(outgoing=True, pattern=r'\.unpin'))
async def unpin_cmd(event):
    """Unpin a message"""
    if not await is_user_admin(client, event.chat_id, event.sender_id):
        return await event.respond("❌ You need to be admin to unpin messages!")
    
    try:
        await client.unpin_message(event.chat_id)
        await event.respond("📌 Message unpinned!")
    except Exception as e:
        await event.respond(f"❌ Error: {str(e)[:100]}")

@client.on(events.NewMessage(outgoing=True, pattern=r'\.pinall'))
async def pinall_cmd(event):
    """Pin all messages in chat (dangerous!)"""
    if not await is_user_admin(client, event.chat_id, event.sender_id):
        return await event.respond("❌ You need to be admin!")
    
    await event.respond("⚠️ **DANGER!** This will pin ALL recent messages!\nType `.yespinall` to confirm or `.no` to cancel.")
    
    @client.on(events.NewMessage(outgoing=True, pattern=r'\.yespinall'))
    async def confirm_pinall(event):
        count = 0
        async for msg in client.iter_messages(event.chat_id, limit=50):
            try:
                await client.pin_message(event.chat_id, msg.id)
                count += 1
                await asyncio.sleep(0.5)
            except:
                pass
        await event.respond(f"📌 Pinned {count} messages!")
        client.remove_event_handler(confirm_pinall)
    
    @client.on(events.NewMessage(outgoing=True, pattern=r'\.no'))
    async def cancel_pinall(event):
        await event.respond("❌ Operation cancelled!")
        client.remove_event_handler(cancel_pinall)

@client.on(events.NewMessage(outgoing=True, pattern=r'\.unpinall'))
async def unpinall_cmd(event):
    """Unpin all messages in chat"""
    if not await is_user_admin(client, event.chat_id, event.sender_id):
        return await event.respond("❌ You need to be admin!")
    
    try:
        await client.unpin_message(event.chat_id, all=True)
        await event.respond("📌 Unpinned all messages!")
    except Exception as e:
        await event.respond(f"❌ Error: {str(e)[:100]}")

@client.on(events.NewMessage(outgoing=True, pattern=r'\.slowmode (\d+)'))
async def slowmode_cmd(event):
    """Set slow mode delay in seconds"""
    if not await is_user_admin(client, event.chat_id, event.sender_id):
        return await event.respond("❌ You need to be admin to set slow mode!")
    
    try:
        delay = int(event.pattern_match.group(1))
        await client.edit_admin(event.chat_id, 'me', slowmode_delay=delay)
        await event.respond(f"⏱️ Slow mode set to {delay} seconds!")
    except Exception as e:
        await event.respond(f"❌ Error: {str(e)[:100]}")

@client.on(events.NewMessage(outgoing=True, pattern=r'\.lock'))
async def lock_cmd(event):
    """Lock the chat (only admins can send)"""
    if not await is_user_admin(client, event.chat_id, event.sender_id):
        return await event.respond("❌ You need to be admin to lock chat!")
    
    try:
        await client.edit_permissions(event.chat_id, None, send_messages=False)
        await event.respond("🔒 Chat locked! Only admins can send messages.")
    except Exception as e:
        await event.respond(f"❌ Error: {str(e)[:100]}")

@client.on(events.NewMessage(outgoing=True, pattern=r'\.unlock'))
async def unlock_cmd(event):
    """Unlock the chat"""
    if not await is_user_admin(client, event.chat_id, event.sender_id):
        return await event.respond("❌ You need to be admin to unlock chat!")
    
    try:
        await client.edit_permissions(event.chat_id, None, send_messages=True)
        await event.respond("🔓 Chat unlocked! Everyone can send messages.")
    except Exception as e:
        await event.respond(f"❌ Error: {str(e)[:100]}")

# ==================== PM ASSISTANT HANDLER ====================
@client.on(events.NewMessage(incoming=True))
async def assistant_handler(event):
    await assistant.handle_message(event)

# ==================== PM ASSISTANT COMMANDS ====================
@client.on(events.NewMessage(outgoing=True, pattern=r"\.(?:a|approve)(?:$|\s)"))
async def approve_cmd(event):
    uid = str(event.chat_id if event.is_private else (await event.get_reply_message()).sender_id) if event.is_private or event.is_reply else None
    if not uid:
        return await event.reply("Reply to a user to approve.")
    if uid not in assistant.data["approved_users"]:
        assistant.data["approved_users"].append(uid)
    assistant.data["warnings"].pop(uid, None)
    assistant._save()
    await assistant.send_message(event, "approved")

@client.on(events.NewMessage(outgoing=True, pattern=r"\.(?:da|disapprove)(?:$|\s)"))
async def disapprove_cmd(event):
    uid = str(event.chat_id if event.is_private else (await event.get_reply_message()).sender_id) if event.is_private or event.is_reply else None
    if not uid:
        return await event.reply("Reply to a user to disapprove.")
    assistant.data["approved_users"] = [u for u in assistant.data["approved_users"] if u != uid]
    assistant.data["warnings"][uid] = 0
    assistant._save()
    await assistant.send_message(event, "disapproved")

@client.on(events.NewMessage(outgoing=True, pattern=r"\.listapproved"))
async def list_approved_cmd(event):
    approved = assistant.data["approved_users"]
    if not approved:
        return await event.reply("No users approved.")
    text = "**Approved Users:**\n"
    for uid in approved:
        info = assistant.data["users"].get(uid, {})
        text += f"• {info.get('name', 'Unknown')} (`{uid}`)\n"
    await event.reply(text)

@client.on(events.NewMessage(outgoing=True, pattern=r"\.setpermitpic"))
async def set_permit_pic_cmd(event):
    if event.reply_to_msg_id:
        msg = await event.get_reply_message()
        if msg.media:
            path = await client.download_media(msg)
            assistant.data["config"]["pmpermit_pic"] = path
            assistant.data["config"]["use_pic"] = True
            assistant._save()
            return await event.reply("✅ Permit picture set")
    await event.reply("Reply to an image with `.setpermitpic`")

@client.on(events.NewMessage(outgoing=True, pattern=r"\.togglepermitpic"))
async def toggle_permit_pic_cmd(event):
    cfg = assistant.data["config"]
    cfg["use_pic"] = not cfg.get("use_pic", True)
    assistant._save()
    await event.reply(f"✅ Picture {'enabled' if cfg['use_pic'] else 'disabled'}")

@client.on(events.NewMessage(outgoing=True, pattern=r"\.block"))
async def block_cmd(event):
    uid = str(event.chat_id if event.is_private else (await event.get_reply_message()).sender_id) if event.is_private or event.is_reply else None
    if not uid:
        return await event.reply("Reply to a user to block.")
    assistant.data["approved_users"] = [u for u in assistant.data["approved_users"] if u != uid]
    assistant.data["warnings"].pop(uid, None)
    assistant.data["user_states"].pop(uid, None)
    assistant._save()
    await client(BlockRequest(int(uid)))
    await event.reply(f"🚫 User blocked.")

# ==================== PM DELETE MODE ====================
@client.on(events.NewMessage(incoming=True))
async def pm_delete_handler(event):
    if pm_delete_enabled and event.is_private and event.sender_id not in [OWNER_ID, EONIX_BOT_OWNER]:
        try:
            await event.delete()
        except:
            pass

@client.on(events.NewMessage(outgoing=True, pattern=r'\.pmdel'))
async def pm_delete_cmd(event):
    global pm_delete_enabled
    pm_delete_enabled = True
    save_pm_delete()
    await event.respond("📬 **PM DELETE ENABLED!**")

@client.on(events.NewMessage(outgoing=True, pattern=r'\.pmdeloff'))
async def pm_delete_off_cmd(event):
    global pm_delete_enabled
    pm_delete_enabled = False
    save_pm_delete()
    await event.respond("✅ **PM DELETE DISABLED!**")

# ==================== ADMIN ONLY MODE ====================
@client.on(events.NewMessage(incoming=True))
async def admin_only_handler(event):
    chat_id = event.chat_id
    if admin_only_chats.get(chat_id, False) and not event.is_private:
        try:
            if event.sender_id and not await is_user_admin(client, chat_id, event.sender_id) and event.sender_id not in [OWNER_ID, EONIX_BOT_OWNER]:
                await event.delete()
        except:
            pass

@client.on(events.NewMessage(outgoing=True, pattern=r'\.adminonly'))
async def admin_only_cmd(event):
    if event.is_private:
        return await event.respond("Groups only!")
    if not await is_user_admin(client, event.chat_id, event.sender_id):
        return await event.respond("You need to be admin!")
    admin_only_chats[event.chat_id] = True
    save_admin_only()
    await event.respond("🔒 **ADMIN ONLY MODE ENABLED!**")

@client.on(events.NewMessage(outgoing=True, pattern=r'\.adminoff'))
async def admin_off_cmd(event):
    if not await is_user_admin(client, event.chat_id, event.sender_id):
        return await event.respond("You need to be admin!")
    if event.chat_id in admin_only_chats:
        del admin_only_chats[event.chat_id]
        save_admin_only()
        await event.respond("🔓 **ADMIN ONLY MODE DISABLED!**")

# ==================== BOT MANAGER COMMANDS ====================
@client.on(events.NewMessage(outgoing=True, pattern=r'\.listbots'))
async def list_bots_cmd(event):
    if not bots_state["bots_list"]:
        res = await event.respond("❌ **Bots list is empty.**")
    else:
        bot_str = "\n".join([f"• @{b}" for b in bots_state["bots_list"]])
        res = await event.respond(f"🤖 **Bot List ({len(bots_state['bots_list'])}):**\n\n{bot_str}")
    asyncio.create_task(delete_after(res, 20.0))

@client.on(events.NewMessage(outgoing=True, pattern=r'\.addlist (.+)'))
async def addlist_cmd(event):
    bot_username = event.pattern_match.group(1).strip().replace("@", "")
    if bot_username not in bots_state["bots_list"]:
        bots_state["bots_list"].append(bot_username)
        save_bot_list()
        res = await event.respond(f"✅ **Added @{bot_username} to list.**")
    else:
        res = await event.respond(f"⚠️ **@{bot_username} is already in list.**")
    asyncio.create_task(delete_after(res, 5.0))

@client.on(events.NewMessage(outgoing=True, pattern=r'\.delbot (.+)'))
async def delbot_cmd(event):
    bot_username = event.pattern_match.group(1).strip().replace("@", "")
    if bot_username in bots_state["bots_list"]:
        bots_state["bots_list"].remove(bot_username)
        save_bot_list()
        res = await event.respond(f"✅ **Removed @{bot_username} from list.**")
    else:
        res = await event.respond(f"❌ **@{bot_username} not found in list.**")
    asyncio.create_task(delete_after(res, 5.0))

@client.on(events.NewMessage(outgoing=True, pattern=r'\.addbots'))
async def add_bots_cmd(event):
    chat_id = event.chat_id
    
    status = await event.respond(f"⏳ **Adding {len(bots_state['bots_list'])} bots...**")
    
    try:
        full_chat = await client.get_entity(chat_id)
    except Exception as e:
        await status.edit(f"❌ **Error:** `{e}`")
        return

    rights = ChatAdminRights(
        change_info=True,
        post_messages=True,
        edit_messages=True,
        delete_messages=True,
        ban_users=True,
        invite_users=True,
        pin_messages=True,
        add_admins=False,
        manage_call=True
    )

    added = 0
    promoted = 0
    total = len(bots_state["bots_list"])

    for i, bot_username in enumerate(bots_state["bots_list"], 1):
        try:
            await status.edit(f"⏳ **Adding @{bot_username}...** ({i}/{total})")
            bot_entity = await client.get_input_entity(bot_username)

            if isinstance(full_chat, Channel):
                await client(InviteToChannelRequest(
                    channel=InputPeerChannel(full_chat.id, full_chat.access_hash),
                    users=[bot_entity]
                ))
            elif isinstance(full_chat, Chat):
                await client(AddChatUserRequest(
                    chat_id=full_chat.id,
                    user_id=bot_entity,
                    fwd_limit=0
                ))
            
            added += 1
            await asyncio.sleep(SAFE_ADD_DELAY)

            await status.edit(f"⏳ **Promoting @{bot_username}...** ({i}/{total})")
            
            if isinstance(full_chat, Channel):
                try:
                    await client(EditAdminRequest(
                        channel=full_chat,
                        user_id=bot_entity,
                        admin_rights=rights,
                        rank="Admin"
                    ))
                except:
                    await client(EditAdminRequest(
                        channel=InputPeerChannel(full_chat.id, full_chat.access_hash),
                        user_id=bot_entity,
                        admin_rights=rights,
                        rank="Admin"
                    ))
            else:
                await client(EditChatAdminRequest(
                    chat_id=full_chat.id,
                    user_id=bot_entity,
                    is_admin=True
                ))
            
            promoted += 1
            await asyncio.sleep(SAFE_PROMOTE_DELAY)
            
        except Exception as e:
            error_msg = str(e)
            if "USER_ALREADY_PARTICIPANT" in error_msg:
                await status.edit(f"⏳ **@{bot_username} already in group. Promoting...** ({i}/{total})")
                try:
                    bot_entity = await client.get_entity(bot_username)
                    if isinstance(full_chat, Channel):
                        try:
                            await client(EditAdminRequest(
                                channel=full_chat,
                                user_id=bot_entity,
                                admin_rights=rights,
                                rank="Admin"
                            ))
                        except:
                            await client(EditAdminRequest(
                                channel=InputPeerChannel(full_chat.id, full_chat.access_hash),
                                user_id=bot_entity,
                                admin_rights=rights,
                                rank="Admin"
                            ))
                    else:
                        await client(EditChatAdminRequest(
                            chat_id=full_chat.id,
                            user_id=bot_entity,
                            is_admin=True
                        ))
                    added += 1
                    promoted += 1
                except:
                    pass
                await asyncio.sleep(SAFE_PROMOTE_DELAY)
            else:
                print(f"Error with {bot_username}: {e}")
                await asyncio.sleep(3)

    await status.edit(f"✅ **Complete!**\n\n🤖 **Added:** {added}/{total}\n👑 **Promoted:** {promoted}/{total}")
    asyncio.create_task(delete_after(status, 15.0))

@client.on(events.NewMessage(outgoing=True, pattern=r'\.takeadmin'))
async def takeadmin_cmd(event):
    chat_id = event.chat_id
    
    status = await event.respond(f"⏳ **Removing admin from {len(bots_state['bots_list'])} bots...**")
    
    try:
        full_chat = await client.get_entity(chat_id)
    except Exception as e:
        await status.edit(f"❌ **Error:** `{e}`")
        return
    
    empty_rights = ChatAdminRights(
        change_info=False,
        post_messages=False,
        edit_messages=False,
        delete_messages=False,
        ban_users=False,
        invite_users=False,
        pin_messages=False,
        add_admins=False,
        manage_call=False
    )

    removed = 0
    total = len(bots_state["bots_list"])

    for i, bot_username in enumerate(bots_state["bots_list"], 1):
        try:
            await status.edit(f"⏳ **Removing admin from @{bot_username}...** ({i}/{total})")
            bot_entity = await client.get_entity(bot_username)
            
            if isinstance(full_chat, Channel):
                try:
                    await client(EditAdminRequest(
                        channel=full_chat,
                        user_id=bot_entity,
                        admin_rights=empty_rights,
                        rank=""
                    ))
                except:
                    await client(EditAdminRequest(
                        channel=InputPeerChannel(full_chat.id, full_chat.access_hash),
                        user_id=bot_entity,
                        admin_rights=empty_rights,
                        rank=""
                    ))
            else:
                await client(EditChatAdminRequest(
                    chat_id=full_chat.id,
                    user_id=bot_entity,
                    is_admin=False
                ))
            removed += 1
            await asyncio.sleep(SAFE_DEMOTE_DELAY)
        except Exception as e:
            error_msg = str(e)
            if "USER_NOT_PARTICIPANT" in error_msg or "NOT_MUTUAL_CONTACT" in error_msg:
                print(f"@{bot_username} not in group")
            else:
                print(f"Demote error for {bot_username}: {e}")
            await asyncio.sleep(2)
            
    await status.edit(f"✅ **Complete!**\n\n👤 **Admin Removed:** {removed}/{total}")
    asyncio.create_task(delete_after(status, 10.0))

@client.on(events.NewMessage(outgoing=True, pattern=r'\.giveadmin'))
async def giveadmin_cmd(event):
    chat_id = event.chat_id
    
    status = await event.respond(f"⏳ **Promoting {len(bots_state['bots_list'])} bots...**")
    
    rights = ChatAdminRights(
        change_info=True,
        post_messages=True,
        edit_messages=True,
        delete_messages=True,
        ban_users=True,
        invite_users=True,
        pin_messages=True,
        add_admins=False,
        manage_call=True
    )
    
    try:
        full_chat = await client.get_entity(chat_id)
    except Exception as e:
        await status.edit(f"❌ **Error:** `{e}`")
        return

    promoted = 0
    total = len(bots_state["bots_list"])

    for i, bot_username in enumerate(bots_state["bots_list"], 1):
        try:
            await status.edit(f"⏳ **Promoting @{bot_username}...** ({i}/{total})")
            bot_entity = await client.get_entity(bot_username)
            
            if isinstance(full_chat, Channel):
                try:
                    await client(EditAdminRequest(
                        channel=full_chat,
                        user_id=bot_entity,
                        admin_rights=rights,
                        rank="Admin"
                    ))
                except:
                    await client(EditAdminRequest(
                        channel=InputPeerChannel(full_chat.id, full_chat.access_hash),
                        user_id=bot_entity,
                        admin_rights=rights,
                        rank="Admin"
                    ))
            else:
                await client(EditChatAdminRequest(
                    chat_id=full_chat.id,
                    user_id=bot_entity,
                    is_admin=True
                ))
            promoted += 1
            await asyncio.sleep(SAFE_PROMOTE_DELAY)
        except Exception as e:
            print(f"Promote error for {bot_username}: {e}")
            await asyncio.sleep(2)
            
    await status.edit(f"✅ **Complete!**\n\n👑 **Promoted:** {promoted}/{total}")
    asyncio.create_task(delete_after(status, 10.0))

@client.on(events.NewMessage(outgoing=True, pattern=r'\.creategc (\d+)'))
async def creategc_cmd(event):
    try:
        count = int(event.pattern_match.group(1))
    except:
        res = await event.respond("❌ **Please provide a valid number.**")
        asyncio.create_task(delete_after(res, 5.0))
        return

    status = await event.respond(f"⏳ **Creating {count} GCs...**")
    
    created = 0
    for i in range(count):
        try:
            title = f"SUKUNA GC {i+1}"
            await status.edit(f"⏳ **Creating GC {i+1}/{count}:** `{title}`")
            
            users_to_add = []
            for bot in bots_state["bots_list"][:10]:
                try:
                    users_to_add.append(await client.get_input_entity(bot))
                except:
                    pass
            
            if users_to_add:
                result = await client(CreateChatRequest(
                    users=users_to_add[:10],
                    title=title
                ))
                
                created += 1
                await status.edit(f"✅ **GC {i+1} Created!** ({created}/{count})")
                await asyncio.sleep(10)
            
        except Exception as e:
            print(f"GC {i+1} error: {e}")
            await asyncio.sleep(8)

    await status.edit(f"✅ **Complete! Created {created}/{count} GCs**")
    asyncio.create_task(delete_after(status, 15.0))

# ==================== SAFE USERS ====================
@client.on(events.NewMessage(outgoing=True, pattern=r'\.safe'))
async def safe_cmd(event):
    args = event.text.strip().split()[1:]
    if not args and not event.is_reply:
        return await event.respond(f"🛡️ Safe users: {len(state.safe_users)}")
    if event.is_reply:
        reply = await event.get_reply_message()
        user_id = reply.sender_id
        username = (await reply.get_sender()).username if hasattr(await reply.get_sender(), 'username') else None
        state.add_safe_user(user_id, username)
        return await event.respond("✅ Protected")
    for arg in args:
        username = arg.lstrip('@')
        try:
            user = await client.get_entity(username)
            state.add_safe_user(user.id, username)
        except:
            pass
    await event.respond(f"✅ Protected {len(args)} users")

# ==================== AUTO DELETE ====================
@client.on(events.NewMessage(incoming=True))
async def auto_delete_handler(event):
    chat_id = event.chat_id
    if not state.auto_delete_chats.get(chat_id, False):
        return
    if hasattr(event, 'action') and event.action is not None:
        try:
            await event.delete()
        except:
            pass
        return
    if not event.sender_id:
        return
    user_id = event.sender_id
    username = None
    try:
        sender = await event.get_sender()
        if hasattr(sender, 'username'):
            username = sender.username
    except:
        pass
    if chat_id in state.delete_target_users and state.delete_target_users[chat_id]:
        if state.should_delete_user(chat_id, user_id, username):
            try:
                await event.delete()
            except:
                pass
        return
    if not state.is_user_safe(user_id, username):
        try:
            await event.delete()
        except:
            pass

@client.on(events.NewMessage(outgoing=True, pattern=r'\.muteall'))
async def muteall_cmd(event):
    state.auto_delete_chats[event.chat_id] = True
    state.save_auto_delete()
    await event.respond("🗑️ **MUTE ALL!**")

@client.on(events.NewMessage(outgoing=True, pattern=r'\.unmuteall'))
async def unmuteall_cmd(event):
    if event.chat_id in state.auto_delete_chats:
        state.auto_delete_chats[event.chat_id] = False
        state.save_auto_delete()
    await event.respond("✅ **UNMUTE ALL!**")

@client.on(events.NewMessage(outgoing=True, pattern=r'\.mute'))
async def mute_user_cmd(event):
    if event.is_reply:
        reply = await event.get_reply_message()
        user_id = reply.sender_id
        username = None
        try:
            sender = await reply.get_sender()
            if hasattr(sender, 'username'):
                username = sender.username
        except:
            pass
        
        state.add_delete_target(event.chat_id, user_id, username)
        
        if not state.auto_delete_chats.get(event.chat_id, False):
            state.auto_delete_chats[event.chat_id] = True
            state.save_auto_delete()
        
        await event.respond("🤐 **MUTED!**")
    else:
        await event.respond("Reply with `.mute`")

@client.on(events.NewMessage(outgoing=True, pattern=r'\.unmute'))
async def unmute_user_cmd(event):
    if event.is_reply:
        reply = await event.get_reply_message()
        user_id = reply.sender_id
        username = None
        try:
            sender = await reply.get_sender()
            if hasattr(sender, 'username'):
                username = sender.username
        except:
            pass
        
        if event.chat_id in state.delete_target_users:
            state.delete_target_users[event.chat_id].discard(user_id)
        
        if event.chat_id in state.delete_target_usernames and username:
            state.delete_target_usernames[event.chat_id].discard(username.lower())
        
        state.save_delete_targets()
        await event.respond("🗣️ **UNMUTED!**")
    else:
        await event.respond("Reply with `.unmute`")

# ==================== COPY PROFILE ====================
@client.on(events.NewMessage(outgoing=True, pattern=r'\.copy'))
async def copy_profile_cmd(event):
    if not event.is_reply:
        return await event.respond("Reply to someone's message with `.copy`")
    try:
        if state.original_name is None:
            me = await client.get_me()
            state.original_name = me.first_name
            photos = await client.get_profile_photos('me', limit=1)
            if photos:
                state.original_photo = photos[0]
        reply = await event.get_reply_message()
        user = await reply.get_sender()
        target_name = user.first_name or "User"
        await client(functions.account.UpdateProfileRequest(first_name=target_name))
        photos = await client.get_profile_photos(user.id, limit=1)
        if photos:
            path = f"/tmp/profile_{user.id}.jpg"
            await client.download_media(photos[0], file=path)
            uploaded = await client.upload_file(path)
            await client(functions.photos.UploadProfilePhotoRequest(file=uploaded))
            os.remove(path)
        await event.respond(f"✅ Copied profile!\nType `.normal` to restore")
    except Exception as e:
        await event.respond(f"❌ Error: {str(e)[:100]}")

@client.on(events.NewMessage(outgoing=True, pattern=r'\.normal'))
async def normal_profile_cmd(event):
    try:
        if state.original_name is None:
            return await event.respond("No original profile saved.")
        await client(functions.account.UpdateProfileRequest(first_name=state.original_name))
        if state.original_photo:
            photos = await client.get_profile_photos('me')
            if photos:
                await client(functions.photos.DeletePhotosRequest(id=[p for p in photos if p.id != state.original_photo.id]))
        await event.respond("✅ Profile restored!")
    except Exception as e:
        await event.respond(f"❌ Error: {str(e)[:100]}")

# ==================== MUSIC PLAYER ====================
@client.on(events.NewMessage(outgoing=True, pattern=r'\.music'))
async def music_cmd(event):
    args = event.text.strip().split(None, 1)
    if len(args) < 2:
        return await event.respond("Usage: `.music <song>`")
    song = args[1].strip()
    status = await event.respond(f"🔍 Searching: {song}...")
    try:
        import yt_dlp
        opts = {'format': 'bestaudio[ext=m4a]/bestaudio', 'outtmpl': '/tmp/music_%(id)s.%(ext)s', 'quiet': True, 'default_search': 'ytsearch1', 'noplaylist': True}
        with yt_dlp.YoutubeDL(opts) as ydl:
            await status.edit(f"⏬ Downloading...")
            info = ydl.extract_info(f"ytsearch1:{song}", download=True)
            if info and 'entries' in info:
                info = info['entries'][0]
            vid = info.get('id', 'unknown')
            audio = f"/tmp/music_{vid}.{info.get('ext', 'm4a')}"
            if not os.path.exists(audio):
                files = glob.glob(f"/tmp/music_{vid}.*")
                audio = files[0] if files else None
            if not audio:
                return await status.edit("❌ Download failed.")
            title = info.get('title', song)
            dur = info.get('duration', 0)
            await status.edit(f"📤 Uploading...")
            await client.send_file(event.chat_id, audio, caption=f"🎵 {title}\n⏱️ {dur//60}:{dur%60:02d}")
            await status.delete()
    except ImportError:
        await status.edit("❌ Install yt-dlp: pip install yt-dlp")
    except Exception as e:
        await status.edit(f"❌ Error: {str(e)[:100]}")

# ==================== AFK SYSTEM ====================
@client.on(events.NewMessage(outgoing=True, pattern=r'\.afk(?:\s+(.*))?'))
async def afk_handler(event):
    uid = event.sender_id
    if uid in afk_users:
        return await event.reply("Already AFK! Use `.unafk`")
    reason = event.pattern_match.group(1) if event.pattern_match.group(1) else "Away"
    afk_users[uid] = {'reason': reason, 'time': time.time()}
    if uid not in afk_stats:
        afk_stats[uid] = {'total': 0, 'duration': 0}
    afk_stats[uid]['total'] += 1
    save_afk_data()
    await event.reply(f"🫡 AFK: {reason}")

@client.on(events.NewMessage(outgoing=True, pattern=r'\.unafk'))
async def unafk_handler(event):
    uid = event.sender_id
    if uid not in afk_users:
        return await event.reply("Not AFK!")
    duration = int(time.time() - afk_users[uid]['time'])
    afk_stats[uid]['duration'] += duration
    del afk_users[uid]
    save_afk_data()
    await event.reply(f"🫡 Back! Duration: {readable_time(duration)}")

@client.on(events.NewMessage(outgoing=True, pattern=r'\.afkstats'))
async def afkstats_handler(event):
    uid = event.sender_id
    if uid not in afk_stats:
        return await event.reply("No AFK stats")
    s = afk_stats[uid]
    await event.reply(f"📊 AFK Stats\nTotal: {s['total']}\nTotal time: {readable_time(s['duration'])}")

@client.on(events.NewMessage(outgoing=True, pattern=r'\.afkquote'))
async def afkquote_handler(event):
    await event.reply(f"💭 {random.choice(AFK_QUOTES)}")

def save_afk_data():
    try:
        with open(AFK_USERS_FILE, 'w') as f:
            json.dump({str(k): {'reason': v['reason'], 'time': v['time']} for k, v in afk_users.items()}, f)
        with open(AFK_STATS_FILE, 'w') as f:
            json.dump({str(k): v for k, v in afk_stats.items()}, f)
    except:
        pass

@client.on(events.NewMessage(incoming=True))
async def afk_watcher(event):
    if event.sender_id in afk_users:
        return
    owner = (await client.get_me()).id
    if owner not in afk_users:
        return
    data = afk_users[owner]
    respond = False
    if event.is_private:
        respond = True
    elif event.is_reply:
        reply = await event.get_reply_message()
        if reply and reply.sender_id == owner:
            respond = True
    elif event.text:
        me = await client.get_me()
        if me.username and f"@{me.username}" in event.text.lower():
            respond = True
    if respond:
        dur = int(time.time() - data['time'])
        await event.reply(f"{random.choice(AFK_QUOTES)}\nReason: {data['reason']}\nDuration: {readable_time(dur)}")

@client.on(events.NewMessage(outgoing=True))
async def afk_auto_remove(event):
    uid = event.sender_id
    if uid in afk_users and not (event.text and 'afk' in event.text.lower()):
        duration = int(time.time() - afk_users[uid]['time'])
        afk_stats[uid]['duration'] += duration
        del afk_users[uid]
        save_afk_data()
        try:
            await event.reply(f"🫡 Welcome back! Duration: {readable_time(duration)}")
        except:
            pass

# ==================== RAID SYSTEM ====================

async def get_target_user(event, target_input):
    """Helper function to get user from various input formats"""
    try:
        if target_input and target_input.isdigit():
            try:
                return await client.get_entity(int(target_input))
            except:
                pass
        
        if target_input and target_input.startswith('@'):
            target_input = target_input[1:]
        
        if target_input:
            try:
                return await client.get_entity(target_input)
            except:
                pass
        
        if event.is_reply:
            reply = await event.get_reply_message()
            return await reply.get_sender()
        
        return None
    except:
        return None

# ==================== SINGLE REPLY RAID ====================

@client.on(events.NewMessage(outgoing=True, pattern=r"\.replyraid (\w+)(?:\s+(.+))?"))
async def activate_reply_raid(event):
    """Activate reply raid - sends 1 reply per message with delay"""
    try:
        raid_type = event.pattern_match.group(1).lower()
        target_input = event.pattern_match.group(2) if event.pattern_match.group(2) else None
        
        valid = ["hindi", "english", "flirthin", "flirteng"]
        if raid_type not in valid:
            return await event.reply("Types: hindi, english, flirthin, flirteng")
        
        target_user = None
        
        if target_input:
            target_user = await get_target_user(event, target_input)
        elif event.is_reply:
            target_user = await get_target_user(event, None)
        
        if not target_user:
            return await event.reply("Please provide a username, user ID, or reply to a message!\nUsage: `.replyraid english @username` or reply to a message")
        
        if target_user.id == EONIX_BOT_OWNER:
            return await event.reply("Cannot raid owner!")
        
        if target_user.id in active_raids["users"]:
            return await event.reply(f"Already raiding {utils.get_display_name(target_user)}")
        
        active_raids["users"][target_user.id] = True
        active_raids["stats"][target_user.id] = 0
        active_raids["start_time"][target_user.id] = time.time()
        active_raids["raid_type"][target_user.id] = raid_type
        
        type_names = {"hindi": "🔥 HINDI", "english": "⚡ ENGLISH", "flirthin": "💕 FLIRTHIN", "flirteng": "💖 FLIRTENG"}
        
        activation_msg = await event.reply(f"{RAID_BANNER}\n🎭 REPLY RAID ACTIVATED!\n🎯 Target: {utils.get_display_name(target_user)}\n🗣️ Type: {type_names[raid_type]}\n⚙️ Delay: {RAID_DELAY}s\n📝 Mode: 1 reply per message")
        
        await asyncio.sleep(3)
        try:
            await activation_msg.delete()
        except:
            pass
        
    except Exception as e:
        await event.reply(f"❌ Error: {str(e)[:100]}")

@client.on(events.NewMessage)
async def handle_reply_raid(event):
    """Handle reply raid - sends 1 reply per message with delay"""
    if event.sender_id in active_raids["users"]:
        try:
            raid_type = active_raids["raid_type"].get(event.sender_id, "english")
            
            if raid_type == "hindi":
                templates = [random.choice(HINDI_RAID_LIST1 + HINDI_RAID_LIST2 + HINDI_RAID_LIST3)]
                template = templates[0]
            elif raid_type == "english":
                template = ENGLISH_RAID[0]
            elif raid_type == "flirthin":
                template = FLIRTHIN_RAID[0]
            else:
                template = FLIRTENG_RAID[0]
            
            emoji = next(ROTATING_EMOJIS)
            msg = template.format(emoji=emoji) if "{emoji}" in template else template
            await event.reply(f"[User](tg://user?id={event.sender_id}) {msg}")
            active_raids["stats"][event.sender_id] += 1
            
            if RAID_DELAY > 0:
                await asyncio.sleep(RAID_DELAY)
            else:
                await asyncio.sleep(2)
                
        except FloodWaitError as e:
            await asyncio.sleep(e.seconds + 1)
        except Exception as e:
            pass

# ==================== TRIPLE REPLY RAID ====================

@client.on(events.NewMessage(outgoing=True, pattern=r"\.replyraid3 (\w+)(?:\s+(.+))?"))
async def activate_triple_reply_raid(event):
    """Activate triple reply raid - sends 3 replies per message with smart delays"""
    try:
        raid_type = event.pattern_match.group(1).lower()
        target_input = event.pattern_match.group(2) if event.pattern_match.group(2) else None
        
        valid = ["hindi", "english", "flirthin", "flirteng"]
        if raid_type not in valid:
            return await event.reply("Types: hindi, english, flirthin, flirteng")
        
        target_user = None
        
        if target_input:
            target_user = await get_target_user(event, target_input)
        elif event.is_reply:
            target_user = await get_target_user(event, None)
        
        if not target_user:
            return await event.reply("Please provide a username, user ID, or reply to a message!\nUsage: `.replyraid3 english @username` or reply to a message")
        
        if target_user.id == EONIX_BOT_OWNER:
            return await event.reply("Cannot raid owner!")
        
        if target_user.id in active_triple_raids["users"]:
            return await event.reply(f"Already triple raiding {utils.get_display_name(target_user)}")
        
        active_triple_raids["users"][target_user.id] = True
        active_triple_raids["stats"][target_user.id] = 0
        active_triple_raids["start_time"][target_user.id] = time.time()
        active_triple_raids["raid_type"][target_user.id] = raid_type
        
        type_names = {"hindi": "🔥 HINDI", "english": "⚡ ENGLISH", "flirthin": "💕 FLIRTHIN", "flirteng": "💖 FLIRTENG"}
        
        activation_msg = await event.reply(f"{RAID_BANNER}\n🎭 TRIPLE REPLY RAID ACTIVATED!\n🎯 Target: {utils.get_display_name(target_user)}\n🗣️ Type: {type_names[raid_type]}\n⚙️ Delay: {RAID_DELAY}s\n📝 Mode: 3 replies per message")
        
        await asyncio.sleep(3)
        try:
            await activation_msg.delete()
        except:
            pass
        
    except Exception as e:
        await event.reply(f"❌ Error: {str(e)[:100]}")

@client.on(events.NewMessage)
async def handle_triple_reply_raid(event):
    """Handle triple reply raid - sends 3 replies per message with smart delays to avoid flood"""
    if event.sender_id in active_triple_raids["users"]:
        try:
            raid_type = active_triple_raids["raid_type"].get(event.sender_id, "english")
            
            if raid_type == "hindi":
                templates = [random.choice(HINDI_RAID_LIST1 + HINDI_RAID_LIST2 + HINDI_RAID_LIST3)]
                template = templates[0]
            elif raid_type == "english":
                template = ENGLISH_RAID[0]
            elif raid_type == "flirthin":
                template = FLIRTHIN_RAID[0]
            else:
                template = FLIRTENG_RAID[0]
            
            for i in range(3):
                emoji = next(ROTATING_EMOJIS)
                msg = template.format(emoji=emoji) if "{emoji}" in template else template
                
                if i == 0:
                    reply_text = f"[User](tg://user?id={event.sender_id}) {msg} 💢"
                elif i == 1:
                    reply_text = f"[User](tg://user?id={event.sender_id}) {msg} 💨"
                else:
                    reply_text = f"[User](tg://user?id={event.sender_id}) {msg} 🎯"
                
                await event.reply(reply_text)
                active_triple_raids["stats"][event.sender_id] += 1
                
                if i < 2:
                    await asyncio.sleep(random.uniform(0.5, 1.0))
            
            if RAID_DELAY > 0:
                await asyncio.sleep(RAID_DELAY)
            else:
                await asyncio.sleep(2.5)
                
        except FloodWaitError as e:
            await asyncio.sleep(e.seconds + 1)
        except Exception as e:
            pass

@client.on(events.NewMessage(outgoing=True, pattern=r"\.stopraid"))
async def stop_all_raids(event):
    """Stop all active raids (both single and triple)"""
    count = 0
    
    if active_raids["users"]:
        count += len(active_raids["users"])
        active_raids["users"].clear()
        active_raids["stats"].clear()
        active_raids["start_time"].clear()
        active_raids["raid_type"].clear()
    
    if active_triple_raids["users"]:
        count += len(active_triple_raids["users"])
        active_triple_raids["users"].clear()
        active_triple_raids["stats"].clear()
        active_triple_raids["start_time"].clear()
        active_triple_raids["raid_type"].clear()
    
    if count == 0:
        return await event.reply("❌ No active raids to stop.")
    
    await event.reply(f"✅ **Stopped {count} active raid(s)!**")

@client.on(events.NewMessage(outgoing=True, pattern=r"\.dreplyraid(?:\s+(.+))?"))
async def deactivate_raid(event):
    try:
        target_input = event.pattern_match.group(1) if event.pattern_match.group(1) else None
        
        uid = None
        
        if target_input:
            target_user = await get_target_user(event, target_input)
            if target_user:
                uid = target_user.id
        elif event.is_reply:
            reply = await event.get_reply_message()
            uid = reply.sender_id
        else:
            return await event.reply("Please provide a username, user ID, or reply to a message!\nUsage: `.dreplyraid @username` or reply to a message")
        
        if uid in active_raids["users"]:
            hits = active_raids["stats"][uid]
            dur = int(time.time() - active_raids["start_time"][uid])
            del active_raids["users"][uid]
            del active_raids["stats"][uid]
            del active_raids["start_time"][uid]
            del active_raids["raid_type"][uid]
            await event.reply(f"✅ RAID STOPPED!\nMessages: {hits}\nDuration: {dur}s")
        elif uid in active_triple_raids["users"]:
            hits = active_triple_raids["stats"][uid]
            dur = int(time.time() - active_triple_raids["start_time"][uid])
            del active_triple_raids["users"][uid]
            del active_triple_raids["stats"][uid]
            del active_triple_raids["start_time"][uid]
            del active_triple_raids["raid_type"][uid]
            await event.reply(f"✅ TRIPLE RAID STOPPED!\nMessages: {hits}\nDuration: {dur}s")
        else:
            await event.reply("No active raid for this user")
    except Exception as e:
        await event.reply(f"❌ Error: {str(e)[:100]}")

@client.on(events.NewMessage(outgoing=True, pattern=r"\.raidinfo"))
async def raid_info(event):
    if not active_raids["users"] and not active_triple_raids["users"]:
        return await event.reply("No active raids")
    
    info = f"{RAID_BANNER}\n🎭 ACTIVE RAIDS\n⚙️ Delay: {RAID_DELAY}s\n\n"
    
    if active_raids["users"]:
        info += "🔹 **SINGLE RAID (1 reply/msg):**\n"
        for uid in active_raids["users"]:
            try:
                user = await client.get_entity(uid)
                dur = time.time() - active_raids["start_time"][uid]
                info += f"🎯 {utils.get_display_name(user)}\n💥 {active_raids['stats'][uid]} msgs | ⏱️ {int(dur)}s\n\n"
            except:
                info += f"🎯 User {uid}\n"
    
    if active_triple_raids["users"]:
        info += "🔸 **TRIPLE RAID (3 replies/msg):**\n"
        for uid in active_triple_raids["users"]:
            try:
                user = await client.get_entity(uid)
                dur = time.time() - active_triple_raids["start_time"][uid]
                info += f"🎯 {utils.get_display_name(user)}\n💥 {active_triple_raids['stats'][uid]} replies | ⏱️ {int(dur)}s\n\n"
            except:
                info += f"🎯 User {uid}\n"
    
    await event.reply(info)

# ==================== SPAM SYSTEM ====================
@client.on(events.NewMessage(outgoing=True, pattern=r"\.spam\s+(\d+)\s+(.+)"))
async def spam_cmd(event):
    try:
        count = int(event.pattern_match.group(1))
        msg = event.pattern_match.group(2).strip()
        if count <= 0 or count > 500:
            return await event.reply("Count 1-500")
        status = await event.reply(f"Spamming {count} times...")
        await event.delete()
        for i in range(count):
            await event.client.send_message(event.chat_id, msg, reply_to=event.reply_to_msg_id)
            await asyncio.sleep(spam_delay)
        await status.edit(f"✅ Sent {count} messages")
        await asyncio.sleep(2)
        await status.delete()
    except Exception as e:
        await event.reply(f"❌ Error: {str(e)[:100]}")

@client.on(events.NewMessage(outgoing=True, pattern=r"\.setspamdelay\s+([\d\.]+)"))
async def set_spam_delay(event):
    global spam_delay
    try:
        delay = float(event.pattern_match.group(1))
        if delay < 0 or delay > 5:
            return await event.reply("Delay 0-5 seconds")
        spam_delay = delay
        await event.reply(f"✅ Spam delay: {delay}s")
    except:
        await event.reply("Usage: `.setspamdelay 0.05`")

# ==================== PURGE ====================
@client.on(events.NewMessage(outgoing=True, pattern=r"^\.purge$"))
async def purge(event):
    if not event.is_reply:
        return await event.reply("Reply to a message")
    if not await is_user_admin(client, event.chat_id, event.sender_id):
        return await event.reply("Need admin rights")
    reply = await event.get_reply_message()
    ids = list(range(reply.id, event.message.id + 1))
    if len(ids) <= 1:
        return await event.reply("No messages")
    for i in range(0, len(ids), 100):
        await client.delete_messages(event.chat_id, ids[i:i+100])
        await asyncio.sleep(0.1)
    conf = await event.reply("✅ Purge complete")
    await asyncio.sleep(2)
    await conf.delete()

# ==================== LEAVE ====================
@client.on(events.NewMessage(outgoing=True, pattern=r'\.leave'))
async def leave_cmd(event):
    chat = await event.get_chat()
    title = getattr(chat, 'title', 'this chat')
    await event.respond(f"👋 Leaving {title}...")
    await asyncio.sleep(0.5)
    await client.delete_dialog(event.chat_id)

# ==================== UPTIME COMMAND ====================
@client.on(events.NewMessage(outgoing=True, pattern=r'\.uptime'))
async def uptime_cmd(event):
    """Check bot uptime"""
    now = datetime.now()
    diff = now - START_TIME
    days = diff.days
    hours = diff.seconds // 3600
    minutes = (diff.seconds % 3600) // 60
    seconds = diff.seconds % 60
    uptime_str = f"🕐 **Uptime:** "
    if days > 0:
        uptime_str += f"{days}d "
    uptime_str += f"{hours}h {minutes}m {seconds}s"
    await event.reply(uptime_str)

# ==================== PING COMMAND ====================
@client.on(events.NewMessage(outgoing=True, pattern=r'\.ping'))
async def ping_cmd(event):
    start = time.time()
    msg = await event.reply("🏓 Pong!")
    end = time.time()
    latency = round((end - start) * 1000)
    await msg.edit(f"🏓 **Pong!**\n⏱️ Latency: `{latency}ms`")

# ==================== HELP MENU ====================
@client.on(events.NewMessage(outgoing=True, pattern=r'\.help'))
async def help_cmd(event):
    help_text = """
╔═══━━── ✦ 𝐒𝚄𝙺𝚄𝙽𝐀-  † 🎀 पूकी !♡ ✦ ──━━═══╗

✧ 🎮 **GAMES**
⤷ .dice          ⟡ Roll a dice 🎲
⤷ .coin          ⟡ Flip a coin 🪙
⤷ .decide        ⟡ Make a decision ❓
⤷ .xogame        ⟡ Play XO game via inline bot ❌⭕

✧ 🎨 **ANIMATIONS**
⤷ .animate <text> ⟡ Simulate typing animation ⌨️
⤷ .spinner [sec] ⟡ Show spinner animation 🔄
⤷ .loveu         ⟡ Rainbow heart animation ❤️
⤷ .matrix [sec]  ⟡ Matrix rain in text 💻
⤷ .hearts <text> ⟡ Bubble hearts around your text 💕
⤷ .countdown <n> ⟡ Count down from n to 0 ⏰
⤷ .wave <text>   ⟡ Text wave effect 🌊
⤷ .mind          ⟡ Animated brain cleanup sequence 🧠
⤷ .explode       ⟡ Explosive animation with a bang 💥
⤷ .dial          ⟡ Simulate a call to a VIP 📞
⤷ .zap           ⟡ Zap someone with a fun animation ⚡
⤷ .huh           ⟡ A confused 'huh?' animation 🤔
⤷ .pingpong      ⟡ Bouncing ball animation 🏓
⤷ .spiral        ⟡ Hypnotic spiral animation 🌀
⤷ .sweets        ⟡ Rotating candy emojis 🍬
⤷ .badass        ⟡ Show off your badass vibe 😎
⤷ .charge        ⟡ Charge up a device animation 🔋

✧ 🔍 **SEARCH**
⤷ .google <query> ⟡ Search Google for anything 🔎

✧ 🛠️ **TOOLS**
⤷ .id            ⟡ Get user/chat ID 🆔
⤷ .dc            ⟡ Get DC info 📡
⤷ .uptime        ⟡ Check bot uptime 🕐
⤷ .ping          ⟡ Check bot response time 🏓

✧ ⚙️ **BOT MANAGER**
⤷ .listbots      ⟡ Show bot list 📋
⤷ .addlist @user ⟡ Add bot to list ➕
⤷ .delbot @user  ⟡ Remove bot ❌
⤷ .addbots       ⟡ Add & promote all 🤖
⤷ .giveadmin     ⟡ Promote all bots 👑
⤷ .takeadmin     ⟡ Demote all bots 🔻
⤷ .creategc <n>  ⟡ Create n groups 🏗️

✧ 🌑 **SILENCE**
⤷ .muteall       ⟡ Mute all non-safe users 🔇
⤷ .unmuteall     ⟡ Unmute all users 🔊
⤷ .mute @user    ⟡ Mute specific user 🤐
⤷ .unmute @user  ⟡ Unmute specific user 🗣️

✧ 🛡️ **PROTECT**
⤷ .safe @user    ⟡ Mark user safe 🧿
⤷ .unsafe @user  ⟡ Remove from safe list 🚫
⤷ .safelist      ⟡ List all safe users 📋
⤷ .clearsafe     ⟡ Clear entire safe list ⚠️

✧ 👑 **ADMIN COMMANDS**
⤷ .ban @user     ⟡ Ban user 🚫
⤷ .unban @user   ⟡ Unban user ✅
⤷ .kick @user    ⟡ Kick user 👢
⤷ .promote @user ⟡ Promote to admin 👑
⤷ .demote @user  ⟡ Demote from admin 📉
⤷ .pin           ⟡ Pin replied message 📌
⤷ .unpin         ⟡ Unpin message 📌
⤷ .pinall        ⟡ Pin all messages (DANGER) ⚠️
⤷ .unpinall      ⟡ Unpin all messages 🔓
⤷ .slowmode <s>  ⟡ Set slow mode ⏱️
⤷ .lock          ⟡ Lock chat (admins only) 🔒
⤷ .unlock        ⟡ Unlock chat 🔓

✧ 🌌 **AFK SYSTEM**
⤷ .afk [reason]  ⟡ Go AFK 🌙
⤷ .unafk         ⟡ Return from AFK ☀️
⤷ .afkstats      ⟡ View AFK statistics 📊
⤷ .afkquote      ⟡ Random AFK quote 💭

✧ ⚔️ **RAID SYSTEM**
⤷ .replyraid <type> @user ⟡ Auto-reply raid (1 reply per msg) 🧠
⤷ .replyraid3 <type> @user ⟡ Triple reply raid (3 replies per msg) 🔥🔥🔥
⤷ .dreplyraid @user ⟡ Stop reply raid 🛑
⤷ .stopraid      ⟡ Stop all raids 🛑
⤷ .raidinfo      ⟡ Show active raids 📡
⤷ .delayraid <s> ⟡ Set raid delay ⏳

✧ 📢 **SPAM SYSTEM**
⤷ .spam <count> <msg> ⟡ Spam messages 💥
⤷ .setspamdelay <s> ⟡ Set spam delay ⏱️

✧ 🧹 **CLEANUP**
⤷ .purge         ⟡ Purge replied messages 🗑️

✧ 🔧 **PM ASSISTANT**
⤷ .approve       ⟡ Approve user in PM ✅
⤷ .disapprove    ⟡ Disapprove user ❌
⤷ .listapproved  ⟡ List approved users 📋
⤷ .block         ⟡ Block user 🚫
⤷ .setpermitpic  ⟡ Set permit picture 🖼️
⤷ .togglepermitpic ⟡ Toggle permit picture 🔄

✧ ⚡ **SYSTEM**
⤷ .pmdel         ⟡ Enable PM delete mode 🧹
⤷ .pmdeloff      ⟡ Disable PM delete mode ✅
⤷ .adminonly     ⟡ Enable admin only mode 🔐
⤷ .adminoff      ⟡ Disable admin only mode 🔓
⤷ .copy          ⟡ Copy user profile 🎭
⤷ .normal        ⟡ Restore original profile 👤
⤷ .music <song>  ⟡ Download & play music 🎵
⤷ .leave         ⟡ Leave current chat 🚪

╚═══━━─ ✦𓆩𝐒𝚄𝙺𝚄𝙽𝐀☘️-  † 🎀 पूकी !♡ ✦ ─━━═══╝
"""
    await event.reply(help_text)

# ==================== MAIN ====================
async def main():
    print("†" * 40)
    print("🎀 𓆩𝐒𝚄𝙺𝚄𝙽𝐀☘️ POOKIE v3.0 🎀")
    print("†" * 40)
    
    await client.start(phone=PHONE)
    me = await client.get_me()
    print(f"\n✅ Logged in as: {me.first_name}")
    print(f"🤖 Configured Bots: {len(bots_state['bots_list'])}")
    print("\n" + "†" * 40)
    print("✨ SUKUNA USERBOT RUNNING!")
    print("🎮 Games with Inline Buttons Enabled!")
    print("✨ Cool Animations Ready!")
    print("⚔️ REPLY RAID: 1 reply per message with auto-delete messages!")
    print("⚔️ TRIPLE RAID: 3 replies per message with anti-flood delays!")
    print("†" * 40)
    print("\n📋 Type .help for commands")
    print("⚡ Press Ctrl+C to stop\n")
    
    await client.run_until_disconnected()

if __name__ == '__main__':
    try:
        logging.basicConfig(level=logging.WARNING)
        client.loop.run_until_complete(main())
    except KeyboardInterrupt:
        print("\n\n👋 Bot stopped")
    except Exception as e:
        print(f"\n❌ Error: {e}")
