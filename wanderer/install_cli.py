"""One-command setup for Wanderer's Node.js environment.

Installs the mineflayer dependencies and compiles the
mineflayer-collectblock plugin so the in-game bot can run.

Usage:
    wanderer-install
"""
import os
import shutil
import subprocess
import sys

MINEFLAYER_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "env", "mineflayer")
COLLECTBLOCK_DIR = os.path.join(MINEFLAYER_DIR, "mineflayer-collectblock")


def _fail(msg):
    print(f"\n[Wanderer] ERROR: {msg}", file=sys.stderr)
    sys.exit(1)


def _run(cmd, cwd):
    print(f"\n[Wanderer] Running: {' '.join(cmd)} (in {cwd})")
    result = subprocess.run(cmd, cwd=cwd)
    if result.returncode != 0:
        _fail(f"Command failed with exit code {result.returncode}: {' '.join(cmd)}")
    return result


def _require_tool(name, install_hint):
    path = shutil.which(name)
    if path is None:
        _fail(
            f"Could not find `{name}` on your system.\n"
            f"  -> {install_hint}"
        )
    return path


def main():
    print("=" * 60)
    print(" Wanderer setup - installing the bot's game environment")
    print("=" * 60)

    if not os.path.isdir(MINEFLAYER_DIR):
        _fail(f"Could not find the mineflayer folder at:\n  {MINEFLAYER_DIR}")

    node_path = _require_tool(
        "node",
        "Download and install Node.js (>= 16.13.0) from https://nodejs.org, "
        "then close and reopen your terminal and try again.",
    )
    npm_path = _require_tool(
        "npm",
        "npm should be bundled with Node.js. Reinstall Node.js from https://nodejs.org "
        "and try again.",
    )

    print(f"[Wanderer] Found Node.js at: {node_path}")

    if not os.path.isdir(COLLECTBLOCK_DIR):
        _fail(f"Could not find the mineflayer-collectblock folder at:\n  {COLLECTBLOCK_DIR}")

    _run([npm_path, "install"], cwd=MINEFLAYER_DIR)

    collectblock_lib = os.path.join(COLLECTBLOCK_DIR, "lib", "index.js")
    if not os.path.isfile(collectblock_lib):
        print(
            f"\n[Wanderer] The mineflayer-collectblock plugin is not compiled yet.\n"
            f"  Compiling it with TypeScript (this is only needed for source installs)..."
        )
        compile_result = subprocess.run(
            [npm_path, "exec", "--", "tsc"], cwd=COLLECTBLOCK_DIR
        )
        if compile_result.returncode != 0:
            print(
                f"\n[Wanderer] WARNING: the TypeScript build reported errors (this is a\n"
                f"  known issue with newer Node/npm versions). Please re-run\n"
                f"  `wanderer-install` after `pip install wanderer-kada` from PyPI,\n"
                f"  which ships the plugin already compiled.",
                file=sys.stderr,
            )
        _run([npm_path, "install"], cwd=MINEFLAYER_DIR)


    print()
    print("=" * 60)
    print(" Wanderer setup complete!")
    print("=" * 60)
    print(
        "\nNext steps:\n"
        "  1. Make sure Minecraft Java Edition 1.19 is installed.\n"
        "  2. Follow the Azure login tutorial in the README to connect your"
        " Microsoft account.\n"
        "  3. Run the bot:\n"
        "       from wanderer import Wanderer\n"
        "       wanderer = Wanderer(azure_login=..., openai_api_key=...)\n"
        "       wanderer.learn()\n"
    )


if __name__ == "__main__":
    main()
