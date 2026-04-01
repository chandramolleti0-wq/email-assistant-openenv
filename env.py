class SimpleEnv:
    def reset(self):
        return {"message": "start"}

    def step(self, action):
        return {"message": "next"}, 1, True, {}