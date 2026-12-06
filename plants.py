FIRSTGID = 512

CROPS = {
    'Wheat Seeds': {'crop':'Wheat', 'first_id': 1, 'stages': 4},
    'Tomato Seeds': {'crop':'Tomato', 'first_id': 7, 'stages': 4},
}

GROW_TIME = 60

class Plant:
    def __init__(self,seed_name):
        self.seed_name = seed_name
        self.data = CROPS[seed_name]
        self.age = 0.0

    @property
    def stage(self):
        last = self.data['stages'] - 1
        return min(last, int(self.age / (GROW_TIME / last)))

    @property
    def progress(self):
        return min(1.0,self.age / GROW_TIME)

    @property
    def grown(self):
        return self.age >= GROW_TIME

    @property
    def gid(self):
        return FIRSTGID + self.data['first_id'] + self.stage

    def update(self,dt):
        if not self.grown:
            self.age += dt