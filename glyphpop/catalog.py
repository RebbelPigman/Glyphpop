"""In-process catalog: emoji, Nerd Font glyphs, kaomoji.

Each entry is (kind, glyph, name, tags). Search is case-insensitive:
every query word must be a substring of kind + glyph + name + tags
(+ Unicode name for emoji). Results are ranked by how well the name matches.
"""

from __future__ import annotations

import unicodedata
from dataclasses import dataclass
from functools import cached_property

KINDS = ("emoji", "nerd", "kaomoji")


@dataclass(frozen=True)
class Entry:
    kind: str
    glyph: str
    name: str
    tags: str

    @cached_property
    def haystack(self) -> str:
        """Lower-case search text: kind, glyph, name, tags, Unicode names."""
        return f"{self.kind} {self.glyph} {self.name} {self.tags} {_unicode_names(self)}".lower()


def _unicode_names(entry: Entry) -> str:
    """Official Unicode names for emoji (e.g. 'FACE WITH TEARS OF JOY')."""
    if entry.kind != "emoji":
        return ""
    names = []
    for ch in entry.glyph:
        name = unicodedata.name(ch, "")
        if name and not name.startswith("VARIATION SELECTOR"):
            names.append(name)
    return " ".join(names)


def _e(glyph: str, name: str, tags: str = "") -> Entry:
    return Entry("emoji", glyph, name, tags)


def _n(glyph: str, name: str, tags: str = "") -> Entry:
    return Entry("nerd", glyph, name, tags)


def _k(glyph: str, name: str, tags: str = "") -> Entry:
    return Entry("kaomoji", glyph, name, tags)


ENTRIES: tuple[Entry, ...] = (
    # --- emoji (common) ---
    _e("😀", "grinning", "smile happy face"),
    _e("😃", "smiley", "happy open mouth"),
    _e("😄", "smile", "happy eyes"),
    _e("😁", "grin", "beaming"),
    _e("😆", "laughing", "squint"),
    _e("😅", "sweat smile", "relief"),
    _e("🤣", "rofl", "floor laugh"),
    _e("😂", "joy", "tears laugh"),
    _e("🙂", "slight smile", "mild"),
    _e("😉", "wink", "flirt"),
    _e("😊", "blush", "pleased"),
    _e("😇", "halo", "innocent angel"),
    _e("🥰", "hearts", "love smile"),
    _e("😍", "heart eyes", "love"),
    _e("🤩", "star struck", "wow"),
    _e("😘", "kiss", "blow"),
    _e("😋", "yum", "tongue"),
    _e("😛", "tongue", "playful"),
    _e("😜", "wink tongue", "silly"),
    _e("🤪", "zany", "goofy"),
    _e("🤨", "raised eyebrow", "skeptic"),
    _e("😐", "neutral", "flat"),
    _e("😑", "expressionless", "blank"),
    _e("😶", "no mouth", "silent"),
    _e("😏", "smirk", "side"),
    _e("😒", "unamused", "meh"),
    _e("🙄", "eye roll", "whatever"),
    _e("😬", "grimace", "awkward"),
    _e("😴", "sleeping", "zzz"),
    _e("😷", "mask", "sick"),
    _e("🤒", "thermometer", "fever"),
    _e("🤯", "exploding head", "mind blown"),
    _e("😎", "sunglasses", "cool"),
    _e("🤓", "nerd face", "glasses"),
    _e("🧐", "monocle", "inspect"),
    _e("😕", "confused", "huh"),
    _e("😟", "worried", "concern"),
    _e("🙁", "slight frown", "sad"),
    _e("😮", "open mouth", "surprise"),
    _e("😯", "hushed", "oh"),
    _e("😲", "astonished", "shock"),
    _e("😳", "flushed", "embarrassed"),
    _e("🥺", "pleading", "puppy"),
    _e("😢", "cry", "tear"),
    _e("😭", "sob", "loud cry"),
    _e("😤", "huff", "steam"),
    _e("😡", "pout rage", "mad"),
    _e("😠", "angry", "mad"),
    _e("🤬", "cursing", "symbols"),
    _e("😈", "smiling imp", "devil"),
    _e("💀", "skull", "dead"),
    _e("💩", "poop", "pile"),
    _e("👻", "ghost", "boo"),
    _e("👽", "alien", "ufo"),
    _e("🤖", "robot", "bot"),
    _e("👍", "thumbs up", "ok yes"),
    _e("👎", "thumbs down", "no"),
    _e("👏", "clap", "applause"),
    _e("🙌", "raised hands", "hooray"),
    _e("🤝", "handshake", "deal"),
    _e("🙏", "pray", "please thanks"),
    _e("💪", "muscle", "flex strong"),
    _e("👀", "eyes", "look"),
    _e("🧠", "brain", "think"),
    _e("❤️", "red heart", "love"),
    _e("🧡", "orange heart", "love"),
    _e("💛", "yellow heart", "love"),
    _e("💚", "green heart", "love"),
    _e("💙", "blue heart", "love"),
    _e("💜", "purple heart", "love"),
    _e("🖤", "black heart", "love"),
    _e("🤍", "white heart", "love"),
    _e("💔", "broken heart", "sad"),
    _e("✨", "sparkles", "shine"),
    _e("⭐", "star", "favorite"),
    _e("🔥", "fire", "hot lit"),
    _e("✅", "check", "done yes"),
    _e("❌", "cross mark", "no"),
    _e("⚠️", "warning", "caution"),
    _e("💡", "bulb", "idea"),
    _e("📌", "pin", "pushpin"),
    _e("📝", "memo", "note write"),
    _e("📁", "folder", "files"),
    _e("📂", "open folder", "files"),
    _e("📦", "package", "box"),
    _e("🔗", "link", "url"),
    _e("🔒", "lock", "secure"),
    _e("🔓", "unlock", "open"),
    _e("⚙️", "gear", "settings"),
    _e("🛠️", "tools", "hammer wrench"),
    _e("💻", "laptop", "computer"),
    _e("🖥️", "desktop", "computer"),
    _e("⌨️", "keyboard", "type"),
    _e("🖱️", "mouse", "click"),
    _e("📱", "phone", "mobile"),
    _e("☕", "coffee", "tea"),
    _e("🍵", "tea", "green"),
    _e("🦦", "otter", "kappa"),
    _e("🐱", "cat face", "meow"),
    _e("🐶", "dog face", "woof"),
    _e("🦊", "fox", "animal"),
    _e("🐧", "penguin", "bird"),
    _e("🐢", "turtle", "slow"),
    _e("🐝", "bee", "busy"),
    _e("🌸", "cherry blossom", "flower"),
    _e("🍀", "clover", "luck"),
    _e("🌙", "crescent moon", "night"),
    _e("☀️", "sun", "day"),
    _e("🌧️", "rain", "cloud"),
    _e("❄️", "snowflake", "cold"),
    # --- nerd font (private-use; needs a Nerd Font installed) ---
    # Codepoints follow Nerd Fonts v3 sets: font-logos (f300+), Font Awesome 4
    # (f000+), devicons (e700+), seti (e5fa+), octicons (f400+), powerline (e0a0+).
    # Distro / OS logos
    _n("\uf313", "nixos", "linux distro nix logo"),
    _n("\uf303", "arch linux", "distro logo"),
    _n("\uf306", "debian", "distro logo"),
    _n("\uf30a", "fedora", "distro logo"),
    _n("\uf31b", "ubuntu", "distro logo"),
    _n("\uf17c", "linux", "tux penguin os"),
    _n("\uf17a", "windows", "os logo"),
    _n("\uf179", "apple", "macos os logo"),
    _n("\uf308", "docker", "container whale logo"),
    # Dev / VCS
    _n("\ue702", "git", "vcs logo"),
    _n("\uf1d3", "git square", "vcs logo"),
    _n("\uf418", "git branch", "vcs octicon"),
    _n("\uf417", "git commit", "vcs octicon"),
    _n("\uf126", "code fork", "git branch vcs"),
    _n("\uf09b", "github", "octocat vcs"),
    _n("\ue0a0", "powerline branch", "git vcs prompt"),
    _n("\ue0a2", "powerline lock", "readonly prompt"),
    _n("\ue0b0", "powerline arrow right", "separator prompt solid"),
    _n("\ue0b1", "powerline arrow right thin", "separator prompt"),
    _n("\ue0b2", "powerline arrow left", "separator prompt solid"),
    _n("\ue0b3", "powerline arrow left thin", "separator prompt"),
    _n("\ue7a8", "rust", "lang ferris"),
    _n("\ue73c", "python", "lang snake"),
    _n("\ue718", "nodejs", "js javascript lang"),
    _n("\ue62b", "vim", "editor"),
    _n("\ue795", "terminal", "shell prompt devicon"),
    _n("\uf120", "terminal prompt", "shell console"),
    _n("\uf121", "code", "brackets source"),
    _n("\uf188", "bug", "debug issue"),
    _n("\uf13c", "css3", "web style"),
    _n("\uf13b", "html5", "web markup"),
    # Files / system
    _n("\uf07b", "folder", "dir directory"),
    _n("\uf07c", "folder open", "dir directory"),
    _n("\uf15b", "file", "doc document"),
    _n("\uf1c0", "database", "db storage"),
    _n("\uf233", "server", "host rack"),
    _n("\uf0c2", "cloud", "weather sync"),
    _n("\uf019", "download", "save arrow"),
    _n("\uf093", "upload", "send arrow"),
    _n("\uf1f8", "trash", "delete bin"),
    _n("\uf013", "gear", "cog settings"),
    _n("\uf023", "lock", "secure"),
    _n("\uf09c", "unlock", "open"),
    _n("\uf084", "key", "password secret"),
    _n("\uf0c1", "link", "chain url"),
    _n("\uf002", "search", "find magnify"),
    _n("\uf0c7", "save", "floppy disk"),
    _n("\uf0c5", "copy", "files clipboard"),
    _n("\uf0ea", "paste", "clipboard"),
    _n("\uf0c4", "cut", "scissors"),
    _n("\uf040", "pencil", "edit write"),
    _n("\uf0e2", "undo", "back revert"),
    _n("\uf021", "refresh", "reload sync"),
    # Status / UI
    _n("\uf00c", "check", "ok done tick"),
    _n("\uf00d", "times", "close x cross"),
    _n("\uf071", "warning", "alert exclamation triangle"),
    _n("\uf06a", "exclamation circle", "alert error"),
    _n("\uf05a", "info", "about information circle"),
    _n("\uf0e7", "bolt", "flash lightning power"),
    _n("\uf005", "star", "favorite"),
    _n("\uf004", "heart", "love"),
    _n("\uf0f3", "bell", "notification alarm"),
    _n("\uf02b", "tag", "label"),
    _n("\uf02e", "bookmark", "save"),
    _n("\uf015", "home", "house"),
    _n("\uf007", "user", "person account"),
    _n("\uf0c0", "users", "group people"),
    _n("\uf0e0", "envelope", "mail email"),
    _n("\uf0ac", "globe", "web world internet"),
    _n("\uf1eb", "wifi", "network wireless"),
    _n("\uf0e4", "dashboard", "gauge tachometer"),
    _n("\uf1b2", "cube", "3d box"),
    _n("\uf135", "rocket", "launch deploy"),
    _n("\uf0f4", "coffee", "cup mug"),
    _n("\uf001", "music", "note audio"),
    _n("\uf028", "volume up", "sound audio speaker"),
    _n("\uf240", "battery full", "power"),
    _n("\uf186", "moon", "night dark"),
    _n("\uf185", "sun", "day light"),
    _n("\uf073", "calendar", "date"),
    _n("\uf017", "clock", "time"),
    _n("\uf030", "camera", "photo"),
    _n("\uf03e", "picture", "image photo"),
    _n("\uf04b", "play", "media start"),
    _n("\uf04c", "pause", "media"),
    _n("\uf04d", "stop", "media"),
    _n("\uf061", "arrow right", "direction"),
    _n("\uf060", "arrow left", "direction"),
    _n("\uf062", "arrow up", "direction"),
    _n("\uf063", "arrow down", "direction"),
    _n("\uf067", "plus", "add"),
    _n("\uf068", "minus", "remove subtract"),
    # --- kaomoji ---
    _k("(◕‿◕)", "happy cute", "smile"),
    _k("(｡♥‿♥｡)", "love eyes", "heart"),
    _k("(╯°□°）╯︵ ┻━┻", "table flip", "rage"),
    _k("┬─┬ノ( º _ ºノ)", "table unflip", "calm"),
    _k("¯\\_(ツ)_/¯", "shrug", "dunno"),
    _k("(´・ω・｀)", "worried", "uwu"),
    _k("(≧▽≦)", "excited", "yay"),
    _k("(╥﹏╥)", "crying", "sad"),
    _k("(¬‿¬)", "smug", "side"),
    _k("(づ｡◕‿‿◕｡)づ", "hug", "give"),
    _k("ʕ•ᴥ•ʔ", "bear", "animal"),
    _k("(•̀ᴗ•́)و", "fist pump", "go"),
    _k("(ง'̀-'́)ง", "fight", "spar"),
    _k("ಠ_ಠ", "look of disapproval", "stare"),
    _k("(¬_¬)", "side eye", "unamused"),
    _k("(ノಠ益ಠ)ノ", "rage arms", "mad"),
    _k("(＾▽＾)", "grin", "happy"),
    _k("(´｡• ᵕ •｡`)", "shy smile", "blush"),
    _k("ヽ(゜∇゜)ノ", "woo", "arms up"),
    _k("(；一_一)", "sweat", "awkward"),
    _k("(￣▽￣)", "chill", "smile"),
    _k("（＾ω＾）", "pleased", "cat"),
    _k("(ﾉ◕ヮ◕)ﾉ*:･ﾟ✧", "sparkle toss", "magic"),
    _k("(づ￣ ³￣)づ", "kiss hug", "smooch"),
    _k("╮(╯▽╰)╭", "shrug alt", "meh"),
    _k("( ˘ ³˘)♥", "kiss heart", "love"),
    _k("（´∀｀）", "relaxed", "ah"),
    _k("(￣ω￣)", "cat mouth", "calm"),
    _k("(•‿•)", "simple smile", "happy"),
    _k("(｡•́︿•̀｡)", "sad cute", "cry"),
    _k("(=^･ω･^=)", "cat", "nya"),
    _k("(ᵔᴥᵔ)", "puppy", "dog"),
    _k("(☞ﾟヮﾟ)☞", "finger guns", "you"),
    _k("☜(ﾟヮﾟ☜)", "finger guns left", "you"),
    _k("(ノ°∀°)ノ⌒･*:.｡. .｡.:*･゜ﾟ･*☆", "throw sparkles", "magic"),
    _k("(* ^ ω ^)", "blush smile", "cute"),
    _k("(o´▽`o)", "happy open", "yay"),
    _k("(´• ω •`)", "soft", "gentle"),
    _k("＼(￣▽￣)／", "banzai", "arms"),
    _k("(￣ー￣)", "smug line", "cool"),
)


def _rank(entry: Entry, q: str, tokens: list[str]) -> int:
    """Lower is better. Assumes every token already matched the haystack."""
    name = entry.name.lower()
    if name == q:
        return 0
    if name.startswith(q):
        return 1
    words = name.split()
    if any(w.startswith(tokens[0]) for w in words):
        return 2
    if q in name:
        return 3
    return 4


def search(query: str, kind: str | None = None) -> list[Entry]:
    """Return matching entries, best first.

    Every whitespace-separated token must appear (substring) in the entry's
    kind, glyph, name, tags, or Unicode name. Empty query lists the whole
    (kind-filtered) catalog in catalog order.
    """
    q = " ".join(query.lower().split())
    pool = ENTRIES
    if kind in KINDS:
        pool = tuple(e for e in pool if e.kind == kind)
    if not q:
        return list(pool)
    tokens = q.split()
    hits = [e for e in pool if all(t in e.haystack for t in tokens)]
    # sorted() is stable, so ties keep catalog order.
    return sorted(hits, key=lambda e: _rank(e, q, tokens))
