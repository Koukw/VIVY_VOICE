"""Shared JA casual-utterance heuristic labels (batch O+/Q/S′/U).

Heuristic only — human review recommended before training.
Fixes from QA batch N:
  - bare というか / じゃなくて no longer force `repair`
  - bare ちょっと (degree/time) no longer force `filler`
  - long backchannel+content → not labeled pure backchannel
Fixes from QA batch Q:
  - bare sentence-final ？ / ? no longer force `filler` (normal questions → plain)
  - bare ellipsis only counts as filler on short turns (≤28)
  - ultra-short question particles (え？／そう？) still filler
Fixes from batch S′:
  - bare でしょうか no longer force `filler` (polite soft questions → plain)
  - でしょうか only counts as filler with nearby hesitation (ellipsis / えっと / うーん)
Fixes from batch U (finalize):
  - bare substring かな no longer matches inside かなり / とかなかった etc.
  - softener かな only when not mid-hiragana-word (lookaround)
"""
from __future__ import annotations

import re

LABELS = ("filler", "backchannel", "repair", "plain")

# Hesitation / softener cues (ちょっと / ellipsis / bare ? / かな / でしょうか handled separately)
FILLER_RE = re.compile(
    r"(うーん|えっと|あの[ー〜]?|まあ|まぁ|多分|たぶん|、、)"
)
# Softener かな: sentence-final / after顿号 / fixed phrases.
# Avoid mid-word (かなり／とかなかった) and 連体形「静かなN」.
KANA_SOFT_RE = re.compile(
    r"(?:どう|そう|なに|何)かな[ぁあー〜]*"
    r"|、\s*かな[ぁあー〜]*(?:[。．！？!?\s…・･]|$)"
    r"|かな[ぁあー〜]*(?:[。．！？!?\s…・･]|$)"
)
# Soft polite でしょうか alone is a question, not hesitation
DESHOU_KA_RE = re.compile(r"でしょうか")
DESHOU_KA_HESITATION_RE = re.compile(r"(…|\.\.\.|、、|えっと|うーん|あの[ー〜]?)")
ELLIPSIS_RE = re.compile(r"(…|\.\.\.)")
# Only very short reaction-questions count as filler hesitation
SHORT_Q_FILLER_RE = re.compile(
    r"^(え|ええ|えっ|なに|何|本当|ほんと|そう|うん|はぁ|はあ|へえ|へー)[？?]+$"
)
# Softener ちょっと only with hesitation context, or ultra-short softener turns
CHOTTO_HESITATION_RE = re.compile(r"(…|\.\.\.|、、|かな|えっと|うーん|あの)")
CHOTTO_SHORT_RE = re.compile(r"^ちょっと([、…]|\.\.\.)?")

BACKCHANNEL_RE = re.compile(
    r"^(なるほど|そうなんです[よねか]|そうですね|はい|うん|ええ|ああ|あぁ|"
    r"へえ|へー|そうか|そっか|たしかに|確かに|わかりました|了解)"
)

# Strong self-repair / retract markers only (no bare というか / じゃなくて)
REPAIR_STRONG_RE = re.compile(
    r"(^いや[、,]|、いや[、,]|言い直|訂正|違う[、,]|違った[、,])"
)
# というか / ていうか only with nearby retract/correction frame
REPAIR_TOIUKA_RE = re.compile(
    r"(いや|違う|違った|じゃなくて|ではなく).{0,16}(というか|ていうか)"
    r"|(というか|ていうか).{0,16}(いや|違う|違った)"
)
# Explicit retract: correction cue immediately before じゃなくて / ではなく
REPAIR_JANAKUTE_RE = re.compile(
    r"(いや|違う|違った|待って|まて)[、,]?.{0,8}(じゃなくて|ではなく)"
)


def is_repair(text: str) -> bool:
    t = text.strip()
    if REPAIR_STRONG_RE.search(t):
        return True
    if REPAIR_TOIUKA_RE.search(t):
        return True
    if REPAIR_JANAKUTE_RE.search(t):
        return True
    return False


def is_filler(text: str) -> bool:
    t = text.strip()
    if SHORT_Q_FILLER_RE.match(t):
        return True
    if FILLER_RE.search(t):
        return True
    if KANA_SOFT_RE.search(t):
        return True
    # Ellipsis alone: only short hesitation turns (not full questions/statements)
    if ELLIPSIS_RE.search(t) and len(t) <= 28:
        return True
    if "ちょっと" in t and CHOTTO_HESITATION_RE.search(t):
        return True
    if CHOTTO_SHORT_RE.match(t) and len(t) <= 15:
        return True
    # でしょうか: only with nearby hesitation cues (not bare soft questions)
    if DESHOU_KA_RE.search(t) and DESHOU_KA_HESITATION_RE.search(t) and len(t) <= 40:
        return True
    return False


def is_backchannel(text: str) -> bool:
    t = text.strip()
    if not BACKCHANNEL_RE.match(t):
        return False
    if len(t) <= 12:
        return True
    if len(t) > 28:
        return False
    # Drop pure-backchannel if a second clause carries real content
    parts = re.split(r"[。．！!？?\n]", t, maxsplit=1)
    if len(parts) > 1 and len(parts[1].strip()) >= 8:
        return False
    return True


def classify(text: str) -> str | None:
    t = text.strip()
    if not t or len(t) > 80:
        return None
    if is_backchannel(t):
        return "backchannel"
    if is_repair(t):
        return "repair"
    if is_filler(t) and len(t) <= 40:
        return "filler"
    if 4 <= len(t) <= 40 and not t.endswith("！") and "!" not in t:
        return "plain"
    return None
