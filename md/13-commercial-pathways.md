# 13. Commercial pathways

The same stack sells to different buyers at different rungs of the ladder.

## First product — drone-towed FPV glider

The [RC demonstrator](09-rc-technology-demonstrator.md) is also a consumer SKU: a foam, no-motor glider with a camera and a dedicated tow release, sold to people who already own a drone.

The customer already bought the expensive part. The tug is their existing multirotor. What they buy is the unpowered airframe, the release, and the independent video link.

Prototype parts cost stays [~A$200–300](11-rc-prototype-economics.md). That is not the sticker.

### Why this buyer

- They already fly, already have a radio, already think in FPV or cinematic video
- A second drone is more of the same. A silent glider after release is a different flight
- No club, winch, or airfield is required for the first experience
- Foam and no motor keep crashes cheap and the legal/noise story simpler than another powered aircraft

### What does not appear to exist

As of 2026, adjacent things exist. The packaged product does not appear to.

| Adjacent | What it is | Why it is not this |
|----------|------------|--------------------|
| DIY drone-tow videos | Hobbyists lash a rope to a 5-inch quad and a modified glider | One-off builds, not a SKU |
| RC aerotow hardware | Multiplex-style releases for plane-towed sailplanes | Assumes a second fixed-wing tug, usually large |
| FPV foam gliders | Ready-to-fly wings and sailplanes | They have motors. Climb energy is onboard |
| Drone payload releases | Airdrop clips and fishing drops | They drop a dead object, not a flying aircraft |
| Human-scale drone tow | Paraglider / hang-glider tugs (~tens of thousands of USD) | Occupied, professional, not a park product |

Interest is visible (people already film “can a drone tow this?”). The gap is a glider designed from the first sketch to be towed by a drone you already own, released on command, and flown on camera after the rope is gone.

### What the box has to get right

- Works with common consumer / FPV quads that have excess thrust — not a proprietary tug
- Independent mechanical-style release on the glider, dedicated servo, not a hook taped to foam
- Camera and VTX independent of the control link
- No motor. If it climbs, the customer’s drone did the work
- Survives early landings (EPP / EPO)
- Instructions that treat the drone as the tug: attachment, tow corridor, abort, release, landing

This product funds and flight-tests the same hardware as Stages 1–6 in [section 10](10-rc-prototype-development.md). It is not a side quest.

### Recommended street prices (inc GST)

Working targets, not quotes. DJI camera-drone owners do not have a 6-channel radio that can fly this glider. FPV builders do. That split drives the ladder.

| SKU | In the box | Street (A$) | Buyer |
| --- | --- | --- | --- |
| Kit | Foam, release, hardware. No electronics. | 149–179 | STEM, workshops, parts-drawer builders |
| PNP | Servos + release installed. Bind your radio. | 229–279 | RC pilots who already have FPV gear |
| **PNP-FPV** | PNP + camera + VTX + battery | **349–399** | FPV owners. First real product. |
| Ready | PNP-FPV + a simple 6–8 ch radio. No goggles. | 479–529 | Camera-drone owners flying line-of-sight first |
| Complete | Ready + analog box goggles | 599–699 | Walk-up. Only after the others work. |

**Lead with PNP-FPV at A$379.** Second SKU: Ready at A$499. Do not put goggles in version one.

Below ~A$200 the product looks like a toy. Above ~A$700 it is selling against another drone.

### Artefacts

- [Investment proposal](../docs/proposals/tow-glide-foam-glider-investment-proposal.pdf) — illustrative A$350k seed ask. Not a forecast.
- [Promotional blueprints](../docs/blueprints/tow-glide-promotional-blueprints.pdf) — five A3 sheets, pitch first. Not manufacturing drawings. Fuselage length 780 mm and tail span 280 mm on those sheets are drawing proportions, not locked spec.

## Other pathways

- Gliding clubs
- Aerospace-sports centres
- Training
- Youth / STEM programs
- Universities
- UAV research
- Autonomous tug technology
- Cargo glider technology
- Electric aviation technology

## How they attach

| Pathway | What they buy first | Later |
|---------|---------------------|--------|
| Drone owners (consumer) | Foam FPV glider + release, flown behind their existing drone | Kits, bigger spans, instrumented versions |
| Gliding clubs | Cheaper / quieter launch (winch, then electric tug) | Higher launch rate, less fuel |
| Aerospace-sports centres | The [public centre](05-public-aerospace-sports-centre.md) model | Recurring fly / learn / build programs |
| Training | Dual ships + predictable launch | Instructor pipeline |
| Youth / STEM | [RC demonstrator](09-rc-technology-demonstrator.md) kits and workshops | Pathways into certificates and engineering |
| Universities | Tow-dynamics and autonomy datasets | Larger unmanned demonstrators |
| UAV research | Instrumented aerotow and cooperative flight | Cargo and formation energy concepts |
| Autonomous tug technology | Software, sensors, release management | Licensed tug operations |
| Cargo glider technology | Unpowered delivery airframes + tug service | Regional cargo loops |
| Electric aviation technology | [Detachable / towed / flying battery](08-electric-touring-aircraft-research.md) research | Range-assist products |

## Sequencing

Do not lead with cargo or occupied autonomous aerotow. Lead with the drone-owner glider, clubs, STEM and RC data. The consumer SKU and the demonstrator are the same airframe. Revenue and evidence should climb the same [ladder](12-technology-development-ladder.md) as the hardware.

## Next

- [14. Long-term platform vision](14-long-term-platform-vision.md)
