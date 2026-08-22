# Tow-Glide

**Making gliding and aerospace more accessible with reusable electric launch aircraft**

[![General arrangement of the unpowered consumer glider](docs/blueprints/02-general-arrangement.png)](docs/blueprints/tow-glide-promotional-blueprints.pdf)

*Promotional three-view of the first product: a foam, motorless first-person-view (FPV) glider. Not a manufacturing drawing. [All five sheets](docs/blueprints/README.md).*

Tow-Glide separates the aircraft that provides power from the aircraft that carries the person, cargo or research equipment. A reusable electric **tug** provides the energy for take-off and climb. The **towed aircraft** then releases, continues its own flight, and lands independently. The tug returns to be used again.

That split is also a way to stop asking one electric powerplant to climb and cruise. Climb wants large propellers and high power for a few minutes; cruise wants modest, efficient propulsion for the rest of the flight. A tug can keep the climb kit and reuse it. A long-distance electric aircraft can keep only what cruise needs — or no motor at all, if it is a glider. See [electric long-distance aircraft](md/03-electric-long-distance-aircraft/08-electric-long-distance-aircraft.md).

This repository explains the idea: its purpose, launch methods, possible uses, safety approach, RC demonstrator and long-term direction.

The first product is a foam, motorless first-person-view (FPV) glider for people who already own a suitable drone. In this first use case, the customer’s drone is the tug. Long-distance electric aircraft remain a later research use of the same tug, not the first SKU.

## Idea tree

```
tow-glide
│
├── 01 Principle
│   ├── 1. Core vision
│   │   ├── Make aerospace sports more accessible
│   │   ├── Reduce dependence on conventional powered-aircraft infrastructure
│   │   ├── Lower launch and participation costs
│   │   ├── Maintain training, competency and safety standards
│   │   ├── Combine recreation + STEM + aerospace R&D
│   │   └── Develop reusable electric/autonomous aerial infrastructure
│   └── 2. Technology principle
│       └── Separate propulsion from payload aircraft
│           ├── Powered reusable tug
│           ├── Supplies takeoff/climb energy
│           ├── Towed aircraft reaches altitude
│           ├── Release
│           ├── Towed aircraft continues independently
│           └── Tug returns and is reused
│
├── 02 Launch, applications and people
│   ├── 3. Launch methods
│   │   ├── Electric winch
│   │   ├── Piloted aerotow
│   │   ├── Electric piloted tug
│   │   └── Autonomous electric tug
│   ├── 4. Application family
│   │   ├── A. Sport gliding
│   │   ├── B. Cargo / delivery gliders
│   │   ├── C. Skydiving — long-term concept
│   │   ├── D. Experimental / research
│   │   └── E. Long-distance electric aircraft
│   ├── 5. Public aerospace-sports centre
│   │   ├── Fly
│   │   ├── Learn
│   │   ├── Build
│   │   └── Develop
│   ├── 6. Participant pathway
│   │   └── Public → intro → dual → solo → certificate → soaring → advanced
│   └── 7. Safety architecture
│       └── Pilot control, independent release, defined corridors, redundancy, progressive testing
│
├── 03 Electric long-distance aircraft
│   └── 8. Electric long-distance aircraft
│       ├── Problem: climb batteries become dead mass in cruise
│       ├── Problem: climb and cruise want different propellers and motors
│       ├── Tow climb, then cruise on own propulsion
│       ├── Concept A — Detachable launch battery
│       ├── Concept B — Towed battery
│       └── Concept C — Flying battery / range extender
│
├── 04 RC demonstrator
│   ├── 9. RC technology demonstrator
│   │   ├── Purpose
│   │   ├── Tug
│   │   └── Towed glider
│   ├── 10. RC prototype development
│   │   └── Stages 1–7: hand launch → autonomous recovery and soaring research
│   └── 11. RC prototype economics
│       └── Prototype BOM ~A$200–300 (not the sticker)
│
└── 05 Scale
    ├── 12. Technology development ladder
    │   └── RC foam → occupied autonomous aerotow
    ├── 13. Commercial pathways
    │   ├── First product: drone-towed FPV glider for existing drone owners
    │   ├── Lead SKU: PNP-FPV, A$379 inc GST (working target)
    │   └── Clubs, centres, STEM, UAV, cargo, long-distance aircraft
    ├── 14. Long-term platform vision
    │   └── Reusable electric aerial infrastructure
    └── 15. FPV glider venue
        ├── Fleet of motorless FPV gliders at a park, shed or warehouse
        ├── Hourly public use; visitors need not own a drone
        ├── Site high-line for height; fans as possible air channels
        ├── Courses and races on stored launch energy
        └── Remote login from home (later; staff stay on site)
```

| Group | # | Document |
| --- | --- | --- |
| 01 Principle | 1 | [Core vision](md/01-principle/01-core-vision.md) |
|  | 2 | [Technology principle](md/01-principle/02-technology-principle.md) |
| 02 Launch, applications and people | 3 | [Launch technologies](md/02-launch-applications-people/03-launch-technologies.md) |
|  | 4 | [Application family](md/02-launch-applications-people/04-application-family.md) |
|  | 5 | [Public aerospace-sports centre](md/02-launch-applications-people/05-public-aerospace-sports-centre.md) |
|  | 6 | [Participant pathway](md/02-launch-applications-people/06-participant-pathway.md) |
|  | 7 | [Safety architecture](md/02-launch-applications-people/07-safety-architecture.md) |
| 03 Electric long-distance aircraft | 8 | [Electric long-distance aircraft](md/03-electric-long-distance-aircraft/08-electric-long-distance-aircraft.md) |
| 04 RC demonstrator | 9 | [RC technology demonstrator](md/04-rc-demonstrator/09-rc-technology-demonstrator.md) |
|  | 10 | [RC prototype development](md/04-rc-demonstrator/10-rc-prototype-development.md) |
|  | 11 | [RC prototype economics](md/04-rc-demonstrator/11-rc-prototype-economics.md) |
| 05 Scale | 12 | [Technology development ladder](md/05-scale/12-technology-development-ladder.md) |
|  | 13 | [Commercial pathways](md/05-scale/13-commercial-pathways.md) |
|  | 14 | [Long-term platform vision](md/05-scale/14-long-term-platform-vision.md) |
|  | 15 | [FPV glider venue](md/05-scale/15-fpv-glider-venue.md) |

## Folder tree

The five `md/` folders are the five branches of the idea tree.

```
tow-glide
├── README.md
├── AGENTS.md
├── md/
│   ├── README.md
│   ├── 01-principle/
│   │   ├── 01-core-vision.md
│   │   └── 02-technology-principle.md
│   ├── 02-launch-applications-people/
│   │   ├── 03-launch-technologies.md
│   │   ├── 04-application-family.md
│   │   ├── 05-public-aerospace-sports-centre.md
│   │   ├── 06-participant-pathway.md
│   │   └── 07-safety-architecture.md
│   ├── 03-electric-long-distance-aircraft/
│   │   └── 08-electric-long-distance-aircraft.md
│   ├── 04-rc-demonstrator/
│   │   ├── 09-rc-technology-demonstrator.md
│   │   ├── 10-rc-prototype-development.md
│   │   └── 11-rc-prototype-economics.md
│   └── 05-scale/
│       ├── 12-technology-development-ladder.md
│       ├── 13-commercial-pathways.md
│       ├── 14-long-term-platform-vision.md
│       └── 15-fpv-glider-venue.md
└── docs/
    ├── README.md
    ├── proposals/
    └── blueprints/
```

## Artefacts

| File | What it is |
| --- | --- |
| [Investment proposal](docs/proposals/tow-glide-foam-glider-investment-proposal.pdf) | Seed memo for the consumer glider. Its figures are an illustrative working model, not a forecast. |
| [Promotional blueprints](docs/blueprints/tow-glide-promotional-blueprints.pdf) | Five A3 sheets that explain the product. They are not manufacturing drawings. |
