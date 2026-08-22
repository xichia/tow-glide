# 2. Technology principle

## Separate propulsion from payload aircraft

The key idea is simple: do not put take-off and climb energy on every aircraft when it only needs that energy for a few minutes. The same split lets the tug keep large, high-power propellers and motors while the towed aircraft keeps only what cruise needs.

```
Powered reusable tug
        ↓
Supplies take-off / climb energy
        ↓
Towed aircraft reaches altitude
        ↓
Release
        ↓
Towed aircraft continues independently
        ↓
Tug returns and is reused
```

## What each side owns

| Role | Owns | Does not own |
|------|------|----------------|
| **Tug** | Climb propulsion, climb energy, tow management and the reuse cycle | The mission after release |
| **Towed aircraft** | Flight after release, its pilot or payload, and its own landing | The energy and climb-sized propulsion used to reach altitude |

## Consequences

- The tug is the shared, reusable asset. It can be electric and reused across many launches.
- The towed aircraft can be simpler, quieter and cheaper to own.
- Each side can keep the propulsion it actually flies: the tug can be sized for a short high-power climb; the towed aircraft can be sized for cruise, or have no motor.
- Safety functions can be separated: the towed aircraft has an independent mechanical release; the tug can abort; the towed aircraft can continue or land.
- One tug family could support sport gliders, cargo gliders, long-distance electric aircraft and research aircraft.

The same principle applies at every scale: radio-controlled (RC) foam aircraft, unmanned demonstrators, a piloted electric tug and, only much later, research into occupied autonomous aerotow.

## Next

- [3. Launch technologies](../02-launch-applications-people/03-launch-technologies/README.md) — winch through autonomous tug
- [8. Electric long-distance aircraft](../03-electric-long-distance-aircraft/08-electric-long-distance-aircraft/README.md) — same principle applied to cruise batteries, motors and propellers
