from config import CHECKPOINT_DEBOUNCE, SAFE_FALL_PX, STUN_FALL_PX, STUN_SECONDS

class CheckpointManager:
    def __init__(self, checkpoints):
        self.items=checkpoints
        self.index=0
        self.spawn=(120,2240)
        self.last_touch=-999.0
        self.fall_start=None
        self.stunned_until=0.0
        self.respawn_at=None
        self.fade_at=None

    def touch_lantern(self,player,now):
        if now-self.last_touch<CHECKPOINT_DEBOUNCE: return False
        for cp in self.items:
            if player.colliderect(cp["rect"]) and cp["index"]>self.index:
                self.index=cp["index"]
                self.spawn=(cp["x"],cp["y"]-30) # 3 stud = 30 px di atas lentera
                self.last_touch=now
                return True
        return False

    def start_fall(self,player):
        if self.fall_start is None: self.fall_start=player.bottom

    def landed(self,player,platform,now):
        if self.fall_start is None: return
        distance=max(0,player.bottom-self.fall_start)
        if platform["tag"]!="SafetyNet":
            if distance>STUN_FALL_PX:
                self.respawn_at=now
                self.fade_at=now
            elif distance>=SAFE_FALL_PX:
                self.stunned_until=now+STUN_SECONDS
        self.fall_start=None

    def fell_out(self,player,world_height,now):
        if player.top>world_height+80:
            self.respawn_at=now
            self.fade_at=now
            return True
        return False

    def respawn(self,player):
        player.x=self.spawn[0]
        player.bottom=self.spawn[1]
        self.fall_start=None

    def locked(self,now):
        return now<self.stunned_until

    def fade_alpha(self,now):
        if self.fade_at is None: return 0
        elapsed=now-self.fade_at
        if elapsed>=0.5:
            self.fade_at=None
            return 0
        half=0.25
        return int(220*(elapsed/half if elapsed<half else 1-(elapsed-half)/half))
