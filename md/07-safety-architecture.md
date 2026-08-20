# 7. Safety architecture

Autonomy and electric tugs are added **around** a glider pilot who already knows how to fly, not instead of one.

## Controls

- **Human glider pilot retains aircraft control** — the occupied towed aircraft is never a passenger pod under tug authority
- **Independent mechanical tow release** — the glider can always drop the rope without asking the tug
- **Tug monitors tow forces** — overload, slack and oscillation are tug-side abort cues
- **Defined tow corridor** — geography and altitude are constrained before autonomy is interesting
- **Communications monitoring** — voice and/or data watch on the tow
- **Navigation redundancy** — no single GNSS or heading source owns the corridor
- **Failure detection** — rope, power, link, and flight-path faults have named responses
- **Emergency termination** — release, wave-off, or tug abort end the tow
- **Progressive flight testing** — RC → unmanned → piloted electric → autonomous, each stage earned

## Independence rule

The glider’s ability to leave the tug must not depend on:

- tug software
- a radio command from the tug
- electrical power on the tug
- a working data link

Mechanical release on the glider is the last word.

## Test discipline

See [10. RC prototype development](10-rc-prototype-development.md) and [12. Technology development ladder](12-technology-development-ladder.md). No stage skips the one below it because a demo looks good.

## Next

- [8. Electric touring aircraft research](08-electric-touring-aircraft-research.md)
