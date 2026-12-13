"""KBK's own flags (KBK tables.c). Each takes KBK's bit, so that the numbers in
an object's values and affects mean the same here; where stock has another flag
on that bit, it gets one past stock's (files hold names, so it does not show)."""

from __future__ import annotations

from rom24 import api

# act_flags
INNER_GUARDIAN = api.flag(api.ActFlag, "inner_guardian", 1 << 3)
NO_TRACK = api.flag(api.ActFlag, "no_track", 1 << 11)
OUTER_GUARDIAN = api.flag(api.ActFlag, "outer_guardian", 1 << 25)
BANKER = api.flag(api.ActFlag, "banker", 1 << 30)

# plr_flags (merc.h PLR_*)
BETRAYER = api.flag(api.PlrFlag, "betrayer", 1 << 10)  # PLR_BETRAYER (K): an empire's traitor (morecabal.c)

# affect_flags (merc.h AFF_*). Stock's AFF_SWIM is on one race, the water fowl,
# and nothing reads it.
LOOKING_GLASS = api.flag(api.AffectFlag, "looking_glass", 1 << 11)
WATERBREATHING = api.flag(api.AffectFlag, "waterbreathing", api.AffectFlag.SWIM, override=True)
CAMOUFLAGE = api.flag(api.AffectFlag, "camouflage", 1 << 30)

# merc.h IMM_SLEEP, which is in no table of names: no mset sets it
IMMUNE_TO_SLEEP = api.flag(api.ImmFlag, "sleep", 1 << 26, settable=False)

# off_flags
STATIC_TRACKING = api.flag(api.OffFlag, "static_tracking", 1 << 22)
SPAM_MURDER = api.flag(api.OffFlag, "spam_murder", 1 << 23)
UNDEAD_DRAIN = api.flag(api.OffFlag, "undead_drain", 1 << 25)
ATTACK_EVIL = api.flag(api.OffFlag, "attack_evil", 1 << 26)
ATTACK_GOOD = api.flag(api.OffFlag, "attack_good", 1 << 27)

# exit_flags
NOBASH = api.flag(api.ExitFlag, "nobash", 1 << 12)
NONOBVIOUS = api.flag(api.ExitFlag, "nonobvious", 1 << 13)
CURRENT = api.flag(api.ExitFlag, "current", 1 << 14)

# room_flags
NO_NEWBIE = api.flag(api.RoomFlag, "no_newbie", 1 << 1)
CABAL = api.flag(api.RoomFlag, "cabal", 1 << 4)
NO_GATE = api.flag(api.RoomFlag, "no_gate", 1 << 20)
CONSECRATED = api.flag(api.RoomFlag, "consecrated", 1 << 21)
NO_SUMMON = api.flag(api.RoomFlag, "no_summon", 1 << 22)
NO_CONSECRATE = api.flag(api.RoomFlag, "no_consecrate", 1 << 23)
NO_ALARM = api.flag(api.RoomFlag, "no_alarm", 1 << 25)
LOW_ONLY = api.flag(api.RoomFlag, "low_only", 1 << 27)
NO_MAGIC = api.flag(api.RoomFlag, "no_magic", 1 << 28)

# extra_flags (merc.h counts these from 1)
FIXED = api.flag(api.ExtraFlag, "fixed", 1 << 17)
METAL = api.flag(api.ExtraFlag, "metal", 1 << 23)
CORPSE_NO_ANIMATE = api.flag(api.ExtraFlag, "corpse_no_animate", 1 << 27)
HIDDEN = api.flag(api.ExtraFlag, "hidden", 1 << 28)
ANTI_NEUTRAL_ETHOS = api.flag(api.ExtraFlag, "anti_neutral_ethos", 1 << 29)
ANTI_CHAOTIC = api.flag(api.ExtraFlag, "anti_chaotic", 1 << 30)
MALEDICTED = api.flag(api.ExtraFlag, "maledicted", 1 << 31)
NO_DISARM = api.flag(api.ExtraFlag, "no_disarm", 1 << 40)  # KBK's 19 is stock's non_metal

# wear_flags
BRAND = api.flag(api.WearFlag, "brand", 1 << 17)
STRAP = api.flag(api.WearFlag, "strap", 1 << 18)

# weapon_type2
LEADER = api.flag(api.WeaponFlag, "leader", 1 << 12)
