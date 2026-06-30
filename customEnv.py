import gymnasium as gym
from gymnasium import spaces
from stable_baselines3.common.env_checker import check_env
from gymnasium.envs.registration import register
import numpy as np

class customEnv(gym.Env):
    metadata = {"render_modes": ["human"], "render_fps": 30}

    def __init__(self):
        super().__init__()
        # Define action and observation space
        # They must be gym.spaces objects
        # Example when using discrete actions:
        self.action_space = spaces.Box(low=-1, high=1, shape=(2,), dtype=np.float32)
        # Example for using image as input (channel-first; channel-last also works):
        self.observation_space = spaces.Box(low=0, high=255,
                                            shape=(10, ), dtype=np.float32)

    def step(self, action):
        observation = np.array([0,0,0,0,0,0,0,0,0,0,], dtype=np.float32)
        reward = -1
        terminated = False
        truncated = False
        info = {}
        return observation, reward, terminated, truncated, info

    def reset(self, seed=None, options=None):
        observation = np.array([0,0,0,0,0,0,0,0,0,0,], dtype=np.float32)
        info = {}
        return observation, info

    def render(self):
        pass

    def close(self):
        pass


if __name__ == "__main__":
    register(
    # unique identifier for the env `name-version`
    id="customEnv-v0",
    # path to the class for creating the env
    # Note: entry_point also accept a class as input (and not only a string)
    entry_point=customEnv,
    # Max number of steps per episode, using a `TimeLimitWrapper`
    max_episode_steps=100,
    )
    env = gym.make("customEnv-v0")