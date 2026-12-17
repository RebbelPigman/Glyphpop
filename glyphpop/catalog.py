"""In-process catalog: emoji, Nerd Font glyphs, kaomoji.

Each entry is (kind, glyph, name, tags). Search is case-insensitive
substring over name + tags + glyph.
"""

from __future__ import annotations

from dataclasses import dataclass

KINDS = ("emoji", "nerd", "kaomoji")


@dataclass(frozen=True)
class Entry:
    kind: str
    glyph: str
    name: str
    tags: str

    def haystack(self) -> str:
        return f"{self.kind} {self.glyph} {self.name} {self.tags}".lower()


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
    _n("\ue7a8", "nixos", "linux distro nf"),
    _n("\uf17c", "linux", "tux nf"),
    _n("\ue62b", "git", "vcs nf"),
    _n("\uf418", "git branch", "vcs nf"),
    _n("\uf417", "git commit", "vcs nf"),
    _n("\uf412", "git merge", "vcs nf"),
    _n("\uf409", "github", "octocat nf"),
    _n("\ue73c", "python", "lang nf"),
    _n("\ue781", "rust", "lang nf"),
    _n("\ue781", "rust alt", "lang nf"),
    _n("\uf313", "folder", "dir nf"),
    _n("\uf07c", "folder open", "dir nf"),
    _n("\uf15b", "file", "doc nf"),
    _n("\uf121", "code", "brackets nf"),
    _n("\uf120", "terminal", "shell nf"),
    _n("\ue795", "terminal alt", "shell nf"),
    _n("\uf013", "gear", "settings nf"),
    _n("\uf023", "lock", "secure nf"),
    _n("\uf09c", "unlock", "open nf"),
    _n("\uf0c1", "link", "chain nf"),
    _n("\uf002", "search", "find nf"),
    _n("\uf0e7", "bolt", "flash nf"),
    _n("\uf005", "star", "favorite nf"),
    _n("\uf004", "heart", "love nf"),
    _n("\uf06a", "warning", "alert nf"),
    _n("\uf05a", "info", "about nf"),
    _n("\uf00c", "check", "ok nf"),
    _n("\uf00d", "times", "close nf"),
    _n("\uf01e", "undo", "back nf"),
    _n("\uf021", "refresh", "reload nf"),
    _n("\uf0c7", "save", "disk nf"),
    _n("\uf0c5", "copy", "clipboard nf"),
    _n("\uf0ea", "paste", "clipboard nf"),
    _n("\uf0c4", "cut", "scissors nf"),
    _n("\uf0e0", "envelope", "mail nf"),
    _n("\uf015", "home", "house nf"),
    _n("\uf007", "user", "person nf"),
    _n("\uf0c0", "users", "group nf"),
    _n("\uf1c0", "database", "db nf"),
    _n("\uf233", "server", "host nf"),
    _n("\uf0ac", "globe", "web nf"),
    _n("\uf1eb", "wifi", "network nf"),
    _n("\uf0e4", "dashboard", "gauge nf"),
    _n("\uf1b2", "cube", "3d nf"),
    _n("\uf1c9", "css3", "web nf"),
    _n("\uf13b", "html5", "web nf"),
    _n("\ue718", "nodejs", "js nf"),
    _n("\ue73e", "react", "js nf"),
    _n("\ue6a9", "docker", "container nf"),
    _n("\uf308", "arch", "linux nf"),
    _n("\uf17a", "windows", "os nf"),
    _n("\uf179", "apple", "os nf"),
    _n("\ue615", "vim", "editor nf"),
    _n("\ue62b", "git logo", "vcs nf"),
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


def search(query: str, kind: str | None = None) -> list[Entry]:
    """Return matching entries. Empty query lists a short head of each kind."""
    q = query.strip().lower()
    pool = ENTRIES
    if kind in KINDS:
        pool = tuple(e for e in pool if e.kind == kind)
    if not q:
        # Keep the popup snappy: first 40 of the filtered pool.
        return list(pool[:40])
    return [e for e in pool if q in e.haystack()]
