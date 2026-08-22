# 9. RC technology demonstrator

The first hardware to build: affordable enough to learn from mistakes, and capable enough to teach us how the tow behaves.

## Purpose

- Provide a low-cost proof of concept
- Study tow dynamics (how the rope and aircraft behave together)
- Test the release mechanism
- Develop first-person-view (FPV) flying practice
- Collect flight data

## Tug

- Conventional multirotor
- Excess thrust capacity
- Tow attachment
- Reusable

A conventional multirotor is not the intended long-term tug, but it is the right first tug. It can hover, hold position and abort easily. Lessons about tow loads and release can later transfer to fixed-wing aircraft.

## Towed glider

- ~1.2 m wingspan
- EPP / EPO foam (tough, flexible model-aircraft foam)
- ~350–470 g mass
- **No motor**
- Carbon reinforcement

It is deliberately unpowered. If it climbs, the tug has done the work.

### Flight controls

- Left aileron
- Right aileron
- Elevator
- Rudder

This conventional four-surface layout provides enough control for tracking the tow and landing properly.

### Tow system

- Reinforced tow point
- Load-spreading structure
- Metal release pin
- Dedicated release servo

The release is a core system, not a hook glued to foam. How the towing load passes into the airframe matters as much as the release pin itself.

### FPV

- Forward camera
- 5.8 GHz analog video transmitter (VTX)
- Independent video link

The video link is separate from the radio-control link. Losing the picture does not mean losing control of the aircraft.

### Control

- 6+ channel receiver
- Independent RC link
- 5 micro servos (4 flight + 1 release)

### Power

- 2S ~850 mAh lithium-polymer (LiPo) battery
- BEC / regulator (power supply for onboard electronics)
- No propulsion load

The battery only powers the receiver, servos, camera and video transmitter.

## Why this airframe

It is small enough for a park or club field, substantial enough to behave realistically under tow, and forgiving enough for the early stages in [section 10](10-rc-prototype-development.md). See [section 11](11-rc-prototype-economics.md) for the cost target.

The same airframe is also the first consumer product: a glider for people who already own a suitable drone. See [13. Commercial pathways](../05-scale/13-commercial-pathways.md). A fleet of the same gliders can also be rented by the hour at a [park, shed or warehouse venue](../05-scale/15-fpv-glider-venue.md).

## Next

- [10. RC prototype development](10-rc-prototype-development.md)
