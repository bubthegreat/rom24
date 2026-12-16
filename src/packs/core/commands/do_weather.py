from __future__ import annotations

import logging

from rom24 import api, handler_game, merc, state_checks

logger = logging.getLogger(__name__)


def do_weather(ctx: api.CommandCtx) -> None:
    """Stock act_info.c do_weather: describe the sky and the wind. Only works outdoors."""
    ch = ctx.ch
    sky_look = ["cloudless", "cloudy", "rainy", "lit by flashes of lightning"]
    if not state_checks.IS_OUTSIDE(ch):
        ch.send("You can't see the weather indoors.\n")
        return

    ch.send(
        "The sky is %s and %s.\n"
        % (
            sky_look[handler_game.weather_info.sky],
            "a warm southerly breeze blows"
            if handler_game.weather_info.change >= 0
            else "a cold northern gust blows",
        )
    )
    return


api.register("weather", do_weather, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
