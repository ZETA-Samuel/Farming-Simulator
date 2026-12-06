FIRSTGID = 512

CROPS = {
    'Wheat Seeds': {'crop':'Wheat', 'first_id': 1, 'stages': 4},
    'Tomato Seeds': {'crop':'Tomato', 'first_id': 7, 'stages': 4},
}

class Plant:
    def __init__(self,seed_name):
        self.seed_name = seed_name
        self.data = CROPS[seed_name]
        self.stage = 0

    @property
    def gid(self):
        return FIRSTGID + self.data['first_id'] + self.stage