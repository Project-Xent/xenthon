import os

import xenthon as xt

HERE = os.path.dirname(os.path.abspath(__file__))
WALLPAPER = r"C:\Windows\Web\Wallpaper\Windows\img0.jpg"


def asset(name):
    return xt.image_source(os.path.join(HERE, "assets", name))


def wallpaper():
    return xt.image_source(WALLPAPER) if os.path.exists(WALLPAPER) else asset("frame.png")
