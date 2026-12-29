#!/usr/bin/env python3
"""
Bus Excuse Generator - u-zbgdsb competition
Generates a creative one-sentence excuse for missing the bus.
"""

import random

EXCUSES = [
    "I was helping an elderly lady cross the street and the light changed.",
    "My alarm clock was possessed by a poltergeist and refused to wake me.",
    "I took a wrong turn at Albuquerque and ended up in a different dimension.",
    "The bus driver and I had a brief argument about punctuality.",
    "I was held hostage by a very persistent door-to-door salesperson.",
    "My shoelace was attacked by an invisible foe and I had to defend myself.",
    "Aliens abducted me for a quick chat about Earth's public transportation.",
    "I was busy saving a squirrel from certain doom.",
    "My reflection in the mirror refused to let me leave the house.",
    "A rogue squirrel had chewed through my bus pass.",
    "I was recruited for an emergency meeting of the neighborhood watch.",
    "The bus driver took a wrong turn and we both got lost.",
    "I was helping a time traveler fix their temporal displacement device.",
    "A spider webs Built my entire commute route.",
    "The bus stop was guarded by a very serious crossing guard.",
]

def main():
    # Write the excuse to /output/entry.txt
    excuse = random.choice(EXCUSES)
    with open('/output/entry.txt', 'w') as f:
        f.write(excuse)
    print(f"Excuse written: {excuse}")

if __name__ == '__main__':
    main()
