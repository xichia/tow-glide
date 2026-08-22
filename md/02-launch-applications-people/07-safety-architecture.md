# 7. Safety architecture

Electric and autonomous tugs are added **around** a glider pilot who remains responsible for flying the glider. They do not replace that pilot.

## Controls

- **The human glider pilot retains control** — an occupied towed aircraft is never a passenger pod controlled by the tug.
- **The tow release is independently mechanical** — the glider pilot can always release the rope without asking the tug.
- **The tug monitors tow forces** — overload, slack and oscillation are reasons for the tug to abort.
- **The tow stays in a defined corridor** — the permitted area and altitude are set before autonomy is considered.
- **Communications are monitored** — the tow has voice and/or data oversight.
- **Navigation has redundancy** — no single satellite-navigation (GNSS) or heading source is solely responsible for keeping the corridor.
- **Failures have named responses** — rope, power, link and flight-path faults each have a response.
- **The tow can be ended safely** — release, wave-off or tug abort ends it.
- **Flight testing is progressive** — RC → unmanned → piloted electric → autonomous; every stage must be earned.

## Independence rule

The glider’s ability to leave the tug must not depend on:

- tug software
- a radio command from the tug
- electrical power on the tug
- a working data link

The glider’s mechanical release is the final authority.

## Test discipline

See [10. RC prototype development](../04-rc-demonstrator/10-rc-prototype-development/README.md) and [12. Technology development ladder](../05-scale/12-technology-development-ladder.md). A convincing demonstration does not justify skipping an earlier stage.

## Next

- [8. Electric long-distance aircraft](../03-electric-long-distance-aircraft/08-electric-long-distance-aircraft/README.md)
