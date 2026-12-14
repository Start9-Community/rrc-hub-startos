#!/usr/bin/env python3
"""Runs before rrcd on every start.

rrcd exits after creating any missing file, so the hub identity has to exist
before it starts. The package seeds rrcd.toml and rooms.toml itself; this
creates the identity on first start and records the hub address it implies, so
the Hub Info action can show it without starting Reticulum.

It also names the hub itself as the founder of every room that has none. rrcd
makes the first person to join a founderless room its founder, which gives them
operator rights and /unregister, so a room made with Create Room would belong
to whoever happened to join it first.
"""
import os

import RNS
import tomlkit

RRCD_DIR = "/data/rrcd"
IDENTITY = os.path.join(RRCD_DIR, "hub_identity")
ADDRESS = os.path.join(RRCD_DIR, "hub_address")
ROOMS = os.path.join(RRCD_DIR, "rooms.toml")

os.makedirs(RRCD_DIR, mode=0o700, exist_ok=True)
os.makedirs("/data/rns", mode=0o700, exist_ok=True)

if not os.path.exists(IDENTITY):
    RNS.Identity().to_file(IDENTITY)
    os.chmod(IDENTITY, 0o600)
    print("Created a new hub identity")

identity = RNS.Identity.from_file(IDENTITY)
if identity is None:
    raise SystemExit(f"Cannot read the hub identity at {IDENTITY}")

address = RNS.Destination.hash(identity, "rrc", "hub").hex()
with open(ADDRESS, "w", encoding="utf-8") as f:
    f.write(address + "\n")
print(f"Hub address: {address}")

if os.path.exists(ROOMS):
    with open(ROOMS, encoding="utf-8") as f:
        doc = tomlkit.parse(f.read())
    rooms = doc.get("rooms", {})
    claimed = [
        name
        for name, room in rooms.items()
        if isinstance(room, dict) and not room.get("founder")
    ]
    for name in claimed:
        rooms[name]["founder"] = identity.hash.hex()
    if claimed:
        tmp = ROOMS + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            f.write(tomlkit.dumps(doc))
        os.replace(tmp, ROOMS)
        print(f"Hub is founder of: {', '.join(claimed)}")
