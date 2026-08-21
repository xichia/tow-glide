# 2. Technology principle

## Separate propulsion from payload aircraft

The key idea is simple: do not put take-off and climb energy on every aircraft when it only needs that energy for a few minutes.

```
Powered reusable tug
        ↓
Supplies takeoff / climb energy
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
| **Tug** | Propulsion, climb energy, tow management and the reuse cycle | The mission after release |
| **Towed aircraft** | Flight after release, its pilot or payload, and its own landing | The energy used to reach altitude |

## Consequences

- The tug is the shared, reusable asset. It can be electric and flown many times a day.
- The towed aircraft can be simpler, quieter and cheaper to own.
- Safety functions can be separated: the glider has an independent mechanical release; the tug can abort; the glider can continue or land.
- One tug family could support sport gliders, cargo gliders and research aircraft.

The same principle applies at every scale: RC foam aircraft, unmanned demonstrators, a piloted electric tug and, only much later, research into occupied autonomous aerotow.

## Next

- [3. Launch technologies](03-launch-technologies.md) — winch through autonomous tug
- [8. Electric touring aircraft research](08-electric-touring-aircraft-research.md) — same principle applied to cruise batteries
