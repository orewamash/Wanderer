import importlib.resources
import wanderer.utils as U


def load_prompt(prompt):
    package_path = str(importlib.resources.files("wanderer"))
    return U.load_text(f"{package_path}/prompts/{prompt}.txt")
