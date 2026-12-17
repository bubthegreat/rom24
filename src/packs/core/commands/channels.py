"""Stock's channels (act_comm.c do_gossip, do_auction, do_music, do_question,
do_answer, do_quote, do_grats), in the order of do_channels. rom24/channels.py
plays them."""

from __future__ import annotations

from rom24 import api

api.channel("gossip", off=api.CommFlag.NOGOSSIP, aliases=(".",))
api.channel("auction", off=api.CommFlag.NOAUCTION, heard_at=api.POS_DEAD)
api.channel("music", off=api.CommFlag.NOMUSIC, to_self="You MUSIC: '$t'", to_others="$n MUSIC: '$t'")
api.channel("question", off=api.CommFlag.NOQUESTION, title="Q/A", listed="Q/A")
api.channel("answer", off=api.CommFlag.NOQUESTION, title="Q/A", listed="")  # it uses the same flag as question
api.channel("quote", off=api.CommFlag.NOQUOTE, listed="Quote")
api.channel("grats", off=api.CommFlag.NOGRATS, to_others="$n grats '$t'")
