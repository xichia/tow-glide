# Tow-Glide

**Making gliding and aerospace more accessible with reusable electric launch aircraft**

[![General arrangement of the unpowered consumer glider](docs/blueprints/02-general-arrangement.png)](docs/blueprints/tow-glide-promotional-blueprints.pdf)

*Promotional three-view of the first product: a foam, motorless first-person-view (FPV) glider. Not a manufacturing drawing. [All five sheets](docs/blueprints/README.md).*

Tow-Glide separates the aircraft that provides power from the aircraft that carries the person, cargo or research equipment. A reusable electric **tug** provides the energy for take-off and climb. The **towed aircraft** then releases, continues its own flight, and lands independently. The tug returns to be used again.

That split is also a way to stop asking one electric powerplant to climb and cruise. Climb wants large propellers and high power for a few minutes; cruise wants modest, efficient propulsion for the rest of the flight. A tug can keep the climb kit and reuse it. A long-distance electric aircraft can keep only what cruise needs — or no motor at all, if it is a glider. See [electric long-distance aircraft](md/03-electric-long-distance-aircraft/08-electric-long-distance-aircraft/README.md).

This repository explains the idea: its purpose, launch methods, possible uses, safety approach, RC demonstrator and long-term direction.

The first product is a foam, motorless first-person-view (FPV) glider for people who already own a suitable drone. In this first use case, the customer’s drone is the tug. Long-distance electric aircraft remain a later research use of the same tug, not the first SKU.

## Idea tree

```
tow-glide
├── README.md
├── AGENTS.md
├── md/
│   ├── 01 Principle
│   │   ├── 1. Core vision
│   │   │   ├── Make aerospace sports more accessible
│   │   │   ├── Reduce dependence on conventional powered-aircraft infrastructure
│   │   │   ├── Lower launch and participation costs
│   │   │   ├── Maintain training, competency and safety standards
│   │   │   ├── Combine recreation + STEM + aerospace R&D
│   │   │   └── Develop reusable electric/autonomous aerial infrastructure
│   │   └── 2. Technology principle
│   │       └── Separate propulsion from payload aircraft
│   │           ├── Powered reusable tug
│   │           ├── Supplies take-off/climb energy
│   │           ├── Towed aircraft reaches altitude
│   │           ├── Release
│   │           ├── Towed aircraft continues independently
│   │           └── Tug returns and is reused
│   ├── 02 Launch, applications and people
│   │   ├── 3. Launch technologies
│   │   │   ├── 3A. Electric winch
│   │   │   ├── 3B. Piloted aerotow
│   │   │   ├── 3C. Electric piloted tug
│   │   │   └── 3D. Autonomous electric tug
│   │   ├── 4. Application family
│   │   │   ├── 4A. Sport gliding
│   │   │   ├── 4B. Cargo / delivery gliders
│   │   │   ├── 4C. Skydiving — long-term concept
│   │   │   ├── 4D. Experimental / research
│   │   │   └── 4E. Long-distance electric aircraft
│   │   ├── 5. Public aerospace-sports centre
│   │   │   ├── 5A. Fly
│   │   │   ├── 5B. Learn
│   │   │   ├── 5C. Build
│   │   │   └── 5D. Develop
│   │   ├── 6. Participant pathway
│   │   │   └── Public → intro → dual → supervised → solo → certificate → soaring → advanced
│   │   └── 7. Safety architecture
│   │       └── Pilot control, independent release, defined corridors, redundancy, progressive testing
│   ├── 03 Electric long-distance aircraft
│   │   └── 8. Electric long-distance aircraft
│   │       ├── Problem: climb batteries become dead mass in cruise
│   │       ├── Problem: climb and cruise want different propellers and motors
│   │       ├── Tow climb, then cruise on own propulsion
│   │       ├── 8A. Detachable launch battery
│   │       ├── 8B. Towed battery
│   │       └── 8C. Flying battery / range extender
│   ├── 04 RC demonstrator
│   │   ├── 9. RC technology demonstrator
│   │   │   ├── 9A. Tug
│   │   │   └── 9B. Towed glider
│   │   ├── 10. RC prototype development
│   │   │   ├── 10-1. Hand-launched passive glider
│   │   │   ├── 10-2. RC-controlled glider
│   │   │   ├── 10-3. FPV glider
│   │   │   ├── 10-4. Low-energy tow testing
│   │   │   ├── 10-5. Remote release testing
│   │   │   ├── 10-6. Full tow → release → FPV landing
│   │   │   └── 10-7. Autonomy research payload
│   │   └── 11. RC prototype economics
│   │       └── Prototype BOM ~A$200–300 (not the sticker)
│   └── 05 Scale
│       ├── 12. Technology development ladder
│       │   └── RC foam → occupied autonomous aerotow
│       ├── 13. Commercial pathways
│       │   ├── 13A. First product: drone-towed FPV glider
│       │   ├── 13B. Other pathways
│       │   └── 13C. FPV glider venue
│       │       ├── Fleet of motorless FPV gliders at a park, shed or warehouse
│       │       ├── Hourly public use; visitors need not own a drone
│       │       ├── Site high-line for height; fans as possible air channels
│       │       ├── Courses and races on stored launch energy
│       │       └── Remote login from home (later; staff stay on site)
│       └── 14. Long-term platform vision
│           └── Reusable electric aerial infrastructure
└── docs/
    ├── proposals/
    └── blueprints/
```

| Group | # | Document |
| --- | --- | --- |
| 01 Principle | 1 | [Core vision](md/01-principle/01-core-vision.md) |
|  | 2 | [Technology principle](md/01-principle/02-technology-principle.md) |
| 02 Launch, applications and people | 3 | [Launch technologies](md/02-launch-applications-people/03-launch-technologies/README.md) |
|  | 3A | [Electric winch](md/02-launch-applications-people/03-launch-technologies/a-electric-winch.md) |
|  | 3B | [Piloted aerotow](md/02-launch-applications-people/03-launch-technologies/b-piloted-aerotow.md) |
|  | 3C | [Electric piloted tug](md/02-launch-applications-people/03-launch-technologies/c-electric-piloted-tug.md) |
|  | 3D | [Autonomous electric tug](md/02-launch-applications-people/03-launch-technologies/d-autonomous-electric-tug.md) |
|  | 4 | [Application family](md/02-launch-applications-people/04-application-family/README.md) |
|  | 4A | [Sport gliding](md/02-launch-applications-people/04-application-family/a-sport-gliding.md) |
|  | 4B | [Cargo / delivery gliders](md/02-launch-applications-people/04-application-family/b-cargo-delivery-gliders.md) |
|  | 4C | [Skydiving — long-term concept](md/02-launch-applications-people/04-application-family/c-skydiving.md) |
|  | 4D | [Experimental / research](md/02-launch-applications-people/04-application-family/d-experimental-research.md) |
|  | 4E | [Long-distance electric aircraft](md/02-launch-applications-people/04-application-family/e-long-distance-electric-aircraft.md) |
|  | 5 | [Public aerospace-sports centre](md/02-launch-applications-people/05-public-aerospace-sports-centre/README.md) |
|  | 5A | [Fly](md/02-launch-applications-people/05-public-aerospace-sports-centre/a-fly.md) |
|  | 5B | [Learn](md/02-launch-applications-people/05-public-aerospace-sports-centre/b-learn.md) |
|  | 5C | [Build](md/02-launch-applications-people/05-public-aerospace-sports-centre/c-build.md) |
|  | 5D | [Develop](md/02-launch-applications-people/05-public-aerospace-sports-centre/d-develop.md) |
|  | 6 | [Participant pathway](md/02-launch-applications-people/06-participant-pathway.md) |
|  | 7 | [Safety architecture](md/02-launch-applications-people/07-safety-architecture.md) |
| 03 Electric long-distance aircraft | 8 | [Electric long-distance aircraft](md/03-electric-long-distance-aircraft/08-electric-long-distance-aircraft/README.md) |
|  | 8A | [Detachable launch battery](md/03-electric-long-distance-aircraft/08-electric-long-distance-aircraft/a-detachable-launch-battery.md) |
|  | 8B | [Towed battery](md/03-electric-long-distance-aircraft/08-electric-long-distance-aircraft/b-towed-battery.md) |
|  | 8C | [Flying battery / range extender](md/03-electric-long-distance-aircraft/08-electric-long-distance-aircraft/c-flying-battery-range-extender.md) |
| 04 RC demonstrator | 9 | [RC technology demonstrator](md/04-rc-demonstrator/09-rc-technology-demonstrator/README.md) |
|  | 9A | [Tug](md/04-rc-demonstrator/09-rc-technology-demonstrator/a-tug.md) |
|  | 9B | [Towed glider](md/04-rc-demonstrator/09-rc-technology-demonstrator/b-towed-glider.md) |
|  | 10 | [RC prototype development](md/04-rc-demonstrator/10-rc-prototype-development/README.md) |
|  | 10-1 | [Hand-launched passive glider](md/04-rc-demonstrator/10-rc-prototype-development/stage-1-hand-launched-passive-glider.md) |
|  | 10-2 | [RC-controlled glider](md/04-rc-demonstrator/10-rc-prototype-development/stage-2-rc-controlled-glider.md) |
|  | 10-3 | [FPV glider](md/04-rc-demonstrator/10-rc-prototype-development/stage-3-fpv-glider.md) |
|  | 10-4 | [Low-energy tow testing](md/04-rc-demonstrator/10-rc-prototype-development/stage-4-low-energy-tow-testing.md) |
|  | 10-5 | [Remote release testing](md/04-rc-demonstrator/10-rc-prototype-development/stage-5-remote-release-testing.md) |
|  | 10-6 | [Full tow → release → FPV landing](md/04-rc-demonstrator/10-rc-prototype-development/stage-6-full-tow-release-fpv-landing.md) |
|  | 10-7 | [Autonomy research payload](md/04-rc-demonstrator/10-rc-prototype-development/stage-7-autonomy-research-payload.md) |
|  | 11 | [RC prototype economics](md/04-rc-demonstrator/11-rc-prototype-economics.md) |
| 05 Scale | 12 | [Technology development ladder](md/05-scale/12-technology-development-ladder.md) |
|  | 13 | [Commercial pathways](md/05-scale/13-commercial-pathways/README.md) |
|  | 13A | [First product](md/05-scale/13-commercial-pathways/a-first-product-fpv-glider.md) |
|  | 13B | [Other pathways](md/05-scale/13-commercial-pathways/b-other-pathways.md) |
|  | 13C | [FPV glider venue](md/05-scale/13-commercial-pathways/c-fpv-glider-venue.md) |
|  | 14 | [Long-term platform vision](md/05-scale/14-long-term-platform-vision.md) |

## Artefacts

| File | What it is |
| --- | --- |
| [Investment proposal](docs/proposals/tow-glide-foam-glider-investment-proposal.pdf) | Seed memo for the consumer glider. Its figures are an illustrative working model, not a forecast. |
| [Promotional blueprints](docs/blueprints/tow-glide-promotional-blueprints.pdf) | Five A3 sheets that explain the product. They are not manufacturing drawings. |
