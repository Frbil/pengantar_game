"""Checkpoint, konsekuensi jatuh, dan respawn untuk P2."""
import config

class CheckpointManager:
    def __init__(self, checkpoints, spawn):
        self.items = checkpoints
        self.index = 0
        self.spawn = tuple(spawn)  # posisi top-left player
        self.last_touch = -999.0
        self.fall_start = None
        self.max_fall_bottom = None
        self.stunned_until = 0.0
        self.respawn_at = None
        self.fade_at = None

    def touch_lantern(self, player, now):
        if now-self.last_touch < config.CHECKPOINT_DEBOUNCE:
            return False
        for cp in self.items:
            if player.colliderect(cp["rect"]) and cp["index"] > self.index:
                self.index = cp["index"]
                # Top-left pemain; 30 px di atas dasar lentera.
                self.spawn = (cp["x"], cp["y"]-30-player.height)
                self.last_touch = now
                return True
        return False

    def begin_fall(self, bottom):
        if self.fall_start is None:
            self.fall_start = bottom
            self.max_fall_bottom = bottom

    def track_fall(self, bottom):
        if self.fall_start is not None:
            self.max_fall_bottom = max(self.max_fall_bottom, bottom)

    def landed(self, platform, now):
        if self.fall_start is None:
            return
        distance = max(0, self.max_fall_bottom-self.fall_start)
        if platform.get("tag") != "SafetyNet":
            if distance > config.STUN_FALL_PX:
                self.request_respawn(now)
            elif distance >= config.SAFE_FALL_PX:
                self.stunned_until = now + config.STUN_SECONDS
        self.fall_start = self.max_fall_bottom = None

    def request_respawn(self, now):
        if self.respawn_at is None:
            self.respawn_at = now
            self.fade_at = now

    def fell_out(self, player, world_height, now):
        if player.top > world_height + 60:
            self.request_respawn(now)
            return True
        return False

    def respawn(self, player):
        player.teleport(*self.spawn)
        self.fall_start = self.max_fall_bottom = None

    def locked(self, now):
        return now < self.stunned_until

    def fade_alpha(self, now):
        if self.fade_at is None:
            return 0
        elapsed = now-self.fade_at
        if elapsed >= config.RESPAWN_FADE:
            self.fade_at = None
            return 0
        half = config.RESPAWN_FADE/2
        return int(220*(elapsed/half if elapsed < half else 1-(elapsed-half)/half))
