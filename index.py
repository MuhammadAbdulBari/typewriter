#!/usr/bin/env python3
"""
Cursed Technique: CODING
A typewriter-style terminal animation.
"""

import sys
import time
import random

# Speed multiplier: 1.0 = normal, 2.0 = twice as fast, 0.5 = half speed.
# Increase this number to make typing/pauses faster.
SPEED = 0.7

# ANSI color codes
PURPLE = "\033[95m"
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
BOLD = "\033[1m"
DIM = "\033[2m"
RESET = "\033[0m"


def type_line(text, color=RESET, delay=0.04, end="\n"):
    """Print text character by character, like it's being typed live."""
    for char in text:
        sys.stdout.write(f"{color}{char}{RESET}")
        sys.stdout.flush()
        # tiny human-like jitter in typing speed (clamped so it never goes negative)
        jitter = (delay + random.uniform(-0.015, 0.025)) / SPEED
        time.sleep(max(0.0, jitter))
    sys.stdout.write(end)
    sys.stdout.flush()


def glitch_pause(seconds=0.6):
    """A dramatic pause, as if the terminal itself is lagging under the curse."""
    time.sleep(seconds / SPEED)


def title_banner():
    banner = r"""
   ____ ___  ____ ___ _   _  ____
  / ___/ _ \|  _ \_ _| \ | |/ ___|
 | |  | | | | | | | ||  \| | |  _
 | |__| |_| | |_| | || |\  | |_| |
  \____\___/|____/___|_| \_|\____|

      THE CURSED TECHNIQUE
"""
    for line in banner.split("\n"):
        type_line(line, color=PURPLE, delay=0.002, end="\n")
    glitch_pause(0.4)


def main():
    os_clear = "\033[2J\033[H"
    sys.stdout.write(os_clear)
    sys.stdout.flush()

    title_banner()
    glitch_pause(0.6)

    lines = [
        (CYAN, "Coding is a high-level cursed technique where developers"),
        (CYAN, "bend logic into reality, summoning apps and websites"),
        (CYAN, "from sheer will and caffeine."),
        (RED, "But every creation harbors invisible curses... bugs,"),
        (RED, "waiting to collapse everything with a single missing semicolon."),
        (YELLOW, 'The developer chants "it works on my machine" as a binding'),
        (YELLOW, "defense, while consulting Stack Overflow like ancient"),
        (YELLOW, "sacred scrolls."),
        (GREEN, "And when all technique fails, they enter VIBECODING:"),
        (BOLD + GREEN, "pure instinct, zero documentation, absolute chaos."),
        (None, ""),
    ]

    for color, line in lines:
        if line == "":
            print()
            glitch_pause(0.25)
            continue
        type_line(line, color=color if color else RESET, delay=0.035)
        glitch_pause(0.15)

    glitch_pause(0.5)

    final = "Somehow... it works."
    sys.stdout.write(f"{BOLD}{DIM}")
    sys.stdout.flush()
    for char in final:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(0.12 / SPEED)
    sys.stdout.write(f"{RESET}\n\n")

    glitch_pause(0.3)
    # type_line("✅ Domain Expansion: PRODUCTION DEPLOYED.", color=BOLD + PURPLE, delay=0.03)
    print()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{RED}[curse interrupted — bug escaped containment]{RESET}")
        sys.exit(1)