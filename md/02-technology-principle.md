# 2. Technology principle

## Separate propulsion from payload aircraft

The core idea is architectural, not incremental. Do not put takeoff and climb energy on every aircraft that only needs it for a few minutes.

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
| **Tug** | Propulsion, climb energy, tow management, reuse cycle | The mission after release |
| **Towed aircraft** | Flight after release, payload or pilot, its own landing | The energy to get to altitude |

## Consequences

- The tug is capital-intensive, electric, and flown many times per day
- The towed aircraft stays simpler, quieter and cheaper to own
- Failure modes can be isolated: independent mechanical release, tug abort, glider continue
- The same tug family can serve sport gliders, cargo gliders and research airframes

This is the same idea at every scale: RC foam, unmanned demonstrator, piloted electric tug, and eventual autonomous occupied aerotow.

## Next

- [3. Launch technologies](03-launch-technologies.md) — winch through autonomous tug
- [8. Electric touring aircraft research](08-electric-touring-aircraft-research.md) — same principle applied to cruise batteries
