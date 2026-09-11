import threading
import time
import os
from pathlib import Path

alarm_thread = None
alarm_active = False
ALARM_PATH = Path(__file__).with_name("alarm.wav")
_pygame = None

def _play_alarm():
    global alarm_active, _pygame
    try:
        if os.name == "nt":
            import winsound

            winsound.PlaySound(
                str(ALARM_PATH),
                winsound.SND_FILENAME | winsound.SND_ASYNC | winsound.SND_LOOP,
            )
        else:
            os.environ.setdefault("PYGAME_HIDE_SUPPORT_PROMPT", "1")
            import pygame

            _pygame = pygame
            if not pygame.mixer.get_init():
                pygame.mixer.init()
            pygame.mixer.music.load(str(ALARM_PATH))
            pygame.mixer.music.play(loops=-1)

        while alarm_active:
            time.sleep(0.1)
    finally:
        _stop_playback()

def start_alarm():
    global alarm_thread, alarm_active
    if not alarm_active:
        alarm_active = True
        alarm_thread = threading.Thread(target=_play_alarm)
        alarm_thread.daemon = True
        alarm_thread.start()

def stop_alarm():
    global alarm_active
    alarm_active = False
    _stop_playback()

def _stop_playback():
    if os.name == "nt":
        import winsound

        winsound.PlaySound(None, winsound.SND_PURGE)
    elif _pygame and _pygame.mixer.get_init():
        _pygame.mixer.music.stop()
