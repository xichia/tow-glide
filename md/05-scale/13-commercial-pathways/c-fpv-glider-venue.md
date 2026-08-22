# 13C. FPV glider venue

A small business that keeps a fleet of the same motorless first-person-view (FPV) gliders at a park, shed or warehouse and charges an hourly rate for public use. Visitors do not need to own a drone or a glider.

This is a [commercial pathway](README.md): a later use of the [RC airframe](../../04-rc-demonstrator/09-rc-technology-demonstrator/README.md) and the [first product](a-first-product-fpv-glider.md). It is not a miniature of the [public aerospace-sports centre](../../02-launch-applications-people/05-public-aerospace-sports-centre/README.md), and it is not the [long-term platform](../14-long-term-platform-vision.md).

## What the site looks like

- A shed or similar store near a park, or a warehouse used as the flying volume
- A working fleet of ~20–50 of the ~1.2 m foam gliders
- Shared radios, goggles, batteries and launch gear owned by the operator
- Staff for briefing, launch, retrieve, repair and, if remote flying is offered, a local abort

The ~20–50 range is a sketch of a small-site fleet, not a requirement.

## What visitors buy

Time on a glider that has no motor. Height comes from site infrastructure, not from a throttle. That time can be spent at the site or, later, from a login at home.

The first commercial product is still the [PNP-FPV glider sold to drone owners](a-first-product-fpv-glider.md). This venue is a different buyer: people who want the flight without buying the aircraft or the tug.

## Launch without putting a motor on the glider

The tug is optional here. The same principle as [section 2](../../01-principle/02-technology-principle.md) still holds: climb energy is not stored on the glider. At a small site that energy can sit in a structure instead of an aircraft.

| Method | What it is | Notes |
| --- | --- | --- |
| High-line, pole or shed-side wire | A line takes the glider up a structure; the glider releases and flies | The distinctive method for a shed or warehouse. A cousin of a high-start, not a tug. |
| Electric winch | Ground-based launch as in [section 3](../../02-launch-applications-people/03-launch-technologies/README.md) | Useful at a park with run-out. |
| Drone tug | A site-owned or visitor-owned multirotor | Optional. Same aerotow as the first product. |
| Hand launch | No infrastructure | Short flights for briefing and landing practice, not a full course. |

If the glider is attached to a line, it still needs an independent mechanical release. That release must not depend on a winch controller, a tug radio command, or a working data link. See [7. Safety architecture](../../02-launch-applications-people/07-safety-architecture.md).

## Staying up, and the fan idea

After release the glider only has the height it was given, plus any lift the site happens to provide.

| Height source | Role |
| --- | --- |
| Launch height | The primary store of energy. The wire, winch or tug buys the glide. |
| Building edge, slope or windward face | Possible ridge lift if the site has one. |
| Natural thermals at a park | Weather-dependent. Not something a venue can promise. |
| Fans as air channels | A hypothesis: fixed fans could make columns or corridors of moving air that the glider uses to regain height. This is not demonstrated. Do not treat it as a performance claim. |

Fans are site infrastructure, like the high-line: they stay on the ground and the glider stays unpowered. Whether a ~1.2 m foam glider can actually climb in that airflow is a test question. A working site would still need guarded inlets, defined fly-through paths, and a briefing that treats the fans as obstacles as well as possible lift.

## A course without an engine

A repeatable circuit is possible if launch energy is standardised and the glider is retrieved and relaunched between attempts.

```
High-line or tug gives height
        ↓
Release
        ↓
Fly the marked course on stored height
        ↓
Land or return to the launch
        ↓
Relaunch
```

Indoor or warehouse flying is limited by ceiling height: glides are short and the high-line’s job is to restore height quickly. A park gives more space and more weather. Neither site puts a motor on the glider.

Races, if they happen, are energy-management events: equal launch, same airframe, no throttle. They are a possible use of a working venue, not a reason to skip briefing or site competence.

## Login from home

The same physical gliders can be flown by someone who is not at the site. They log in, take a booked slot, see the onboard camera, and fly. The aircraft, the high-line, the fans and the retrieve stay where they are.

This is not a simulator, and it is not a change to the [canonical glider](../../04-rc-demonstrator/09-rc-technology-demonstrator/README.md). The airframe still uses a local radio and an independent analog video link. The site adds a ground station that forwards sticks and picture over the internet. If the home link dies, the local radio and a named failsafe still have to fly or end the flight. The internet is not the control link.

A remote slot still needs a person at the shed: launch, retrieve, keep people out of the flying volume, and abort if the picture or the sticks stop making sense. Logging in from home does not remove staff.

Latency, drop-outs and a second-hand picture are expected. Analog FPV at the field is not the same as a browser window. Do not treat a working on-site circuit as proof that the same circuit is flyable from another city.

If the glider is on a launch line, it must still be able to leave that line without a working home connection. A local failsafe or a staff release is the independent path; a mouse click over the internet is not. See [7. Safety architecture](../../02-launch-applications-people/07-safety-architecture.md).

A warehouse with a closed flying volume is a more contained place to try this than a public park. It remains a later use of a working on-site venue, not a reason to skip one.

## How this differs from the public centre

| | [Aerospace-sports centre](../../02-launch-applications-people/05-public-aerospace-sports-centre/README.md) | This venue |
| --- | --- | --- |
| Aircraft | Occupied gliders, plus RC as a workshop | The RC FPV glider only |
| Launch | Winch and tug operations | High-line first; tug optional |
| Outcome | Fly, learn, build, develop; certificate pathway | Hourly FPV time; possible courses, races and remote slots |
| Visitor | Member of the public on a flying pathway | Member of the public who need not own a drone, and need not be on site |

The venue does not replace the centre, and it is not a shortcut onto the [Glider Pilot Certificate pathway](../../02-launch-applications-people/06-participant-pathway.md).

## Competence still applies

Accessibility does not create a shortcut around training. Paying an hourly rate, or logging in from home, does not make an unbriefed FPV circuit safe.

A site still needs:

- A briefing before the goggles go on, including a remote briefing for a home slot
- Defined flying limits (area, height, people, fans and other obstacles)
- A way to land without the picture (the video link is independent of control, but the pilot still has to fly)
- A local abort when the home link is the thing that fails
- Retrieve and repair as normal operations, not exceptions

Foam and no motor keep crashes cheaper. They do not make crashes harmless.

## Sequencing

Do not start the company here. The airframe, release and FPV practice come from [sections 9–11](../../04-rc-demonstrator/09-rc-technology-demonstrator/README.md) and the first product in [section 13A](a-first-product-fpv-glider.md). A venue is a way to use many of those gliders once they exist. Remote login is a later layer on that venue, after an on-site circuit is routine.

## Next

- [13. Commercial pathways](README.md)
- [13A. First product](a-first-product-fpv-glider.md)
- [14. Long-term platform vision](../14-long-term-platform-vision.md)
- [3. Launch technologies](../../02-launch-applications-people/03-launch-technologies/README.md)
- [5. Public aerospace-sports centre](../../02-launch-applications-people/05-public-aerospace-sports-centre/README.md)
- [Idea tree](../../README.md)
