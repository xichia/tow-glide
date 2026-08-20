# 9. RC technology demonstrator

The first hardware that should exist. Cheap enough to crash, instrumented enough to teach tow dynamics.

## Purpose

- Low-cost proof of concept
- Study tow dynamics
- Test releases
- Develop FPV operation
- Generate flight data

## Tug

- Conventional multirotor
- Excess thrust capacity
- Tow attachment
- Reusable

A multirotor is the wrong long-term tug and the right first tug. Hover, position and abort are easy. Tow-load and release lessons transfer to fixed-wing later.

## Towed glider

- ~1.2 m wingspan
- EPP / EPO foam
- ~350–470 g target
- **No motor**
- Carbon reinforcement

Unpowered on purpose. If it climbs, the tug did the work.

### Flight controls

- Left aileron
- Right aileron
- Elevator
- Rudder

Four surfaces, conventional layout. Enough authority for tow tracking and a proper landing.

### Tow system

- Reinforced tow point
- Load-spreading structure
- Metal release pin
- Dedicated release servo

The release is a first-class subsystem, not a hook glued to foam. Load path into the airframe matters as much as the pin.

### FPV

- Forward camera
- 5.8 GHz analog VTX
- Independent video link

Video is independent of the control link. A lost picture is not a lost aircraft.

### Control

- 6+ channel receiver
- Independent RC link
- 5 micro servos (4 flight + 1 release)

### Power

- 2S ~850 mAh LiPo
- BEC / regulator
- No propulsion load

The pack only feeds receiver, servos, camera and VTX.

## Why this airframe

Small enough for a park or club field. Heavy enough to tow honestly. Soft enough to survive the early stages in [section 10](10-rc-prototype-development.md). Cost target in [section 11](11-rc-prototype-economics.md).

The same airframe is the first consumer product: sell the glider to people who already own a drone. See [13. Commercial pathways](13-commercial-pathways.md).

## Next

- [10. RC prototype development](10-rc-prototype-development.md)
