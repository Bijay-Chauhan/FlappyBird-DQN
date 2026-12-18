from collections import deque
import random

class ReplayMemory():
    def __init__(self, maxlen, seed=None):
        # create FIFO deque => Experience replay
        self.memory = deque([], maxlen=maxlen)

    # def append(self, new_exp):
    #     self.memory.append(new_exp)

    def append(self, state, action, next_state, reward, terminated):
        self.memory.append((state, action, next_state, reward, terminated))

    def sample(self, sample_size):
        return random.sample(self.memory, sample_size)

    def __len__(self):
        return len(self.memory)