# Road Design: Layout, Lines & Traffic Lights

How to build roads that look and work like real ones: how wide they are, how they curve and meet, which lines are
painted where and what each one means, and how traffic lights are placed, timed and obeyed. Players see roads every
day, so a yellow line on the wrong side or a green light in two crossing directions looks wrong at once, even to
someone who can't say why.

The numbers are real-world ones. A realistic game keeps to them; a stylized or arcade game can widen lanes and soften
curves, but keeps the logic (what a line means, who has the green), because that is what players read. For where roads go
on a map, see [City zones and their models](city-zones.md); for asphalt, wear and lighting, see
[Realistic 3D in detail](realistic-3d.md).

## Contents

1. [Pick a country first](#1-pick-a-country-first)
2. [Road types and widths](#2-road-types-and-widths)
3. [Shape: curves, slopes and edges](#3-shape-curves-slopes-and-edges)
4. [Lines along the road](#4-lines-along-the-road)
5. [Markings across the road](#5-markings-across-the-road)
6. [Intersections](#6-intersections)
7. [Traffic lights: the hardware](#7-traffic-lights-the-hardware)
8. [Traffic lights: timing and logic](#8-traffic-lights-timing-and-logic)
9. [Traffic that obeys the road](#9-traffic-that-obeys-the-road)
10. [Signs and street furniture](#10-signs-and-street-furniture)
11. [Building it in a game](#11-building-it-in-a-game)
12. [Finding the assets](#12-finding-the-assets)
13. [Checks before shipping](#13-checks-before-shipping)
14. [Sources](#14-sources)

## 1. Pick a country first

Line colors, signal positions and the driving side change by country, and mixing them is the most common mistake. Choose
one set for the whole map and write it down in the game's own docs. An invented place still picks one set.

| | United States style | UK style | Mainland Europe style |
|---|---|---|---|
| Drives on | Right | Left | Right |
| Line between opposing traffic | Yellow | White | White in most countries |
| Line between lanes going the same way | White | White | White |
| Traffic lights stand | On the far side of the intersection, often overhead | At the stop line, repeated on the far side | At the stop line, sometimes repeated overhead |
| Light sequence | Green, yellow, red, green | Green, amber, red, red and amber together, green | Often as the UK; varies by country |
| Turning on red | Right turn after a full stop in most places | Never without a green arrow | Rarely, only where a sign or arrow allows it |
| Unsignalled priority | Stop signs, four-way stops | Give-way lines, roundabouts | Give-way signs, priority to the right, roundabouts |

Canada and South Korea also use a yellow center line. Japan drives on the left with a white center line that turns yellow
where passing is banned. For a map set in a real country, check that country's own manual or street photos.

The rest of this guide describes driving on the right. For driving on the left, mirror everything, including arrows,
signal poles, turn lanes and the direction of travel around a roundabout (counterclockwise when driving on the right,
clockwise when driving on the left).

## 2. Road types and widths

Real networks are a hierarchy: many small quiet streets feed a few big ones. Give each type its own width, speed and
markings, so players can tell where they are and how fast to go.

| Type | Lanes (total) | Lane width | Typical speed | What makes it read right |
|---|---|---|---|---|
| Alley | 1 | 3 to 4 m overall | 10 to 15 km/h | No lines, no sidewalk, drains, bins, back doors |
| Residential street | 2 | 3 m | 30 to 40 km/h | Often no center line, parked cars, driveways, trees |
| Main or collector street | 2 to 3 | 3 to 3.3 m | 40 to 50 km/h | Center line, parking bays, crosswalks, bus stops |
| Arterial | 4 to 6 | 3 to 3.5 m | 50 to 70 km/h | Lane lines, turn lanes, median, traffic lights |
| Rural road | 2 | 3 to 3.6 m | 70 to 90 km/h | Center and edge lines, shoulders, ditches, guardrails on drops |
| Highway | 4 or more, divided | 3.6 m | 100 to 120 km/h | Median barrier, wide shoulders, ramps, no crossings or driveways |

Parts beside the lanes:

| Part | Size |
|---|---|
| Parallel parking lane | 2 to 2.5 m wide, about 6 to 7 m per car |
| Bike lane | 1.5 to 2 m |
| Sidewalk | 1.5 to 2 m on a quiet street, 3 to 5 m by shops |
| Curb | 0.1 to 0.15 m high; drops to road level at crosswalks and driveways |
| Median | 1.2 m or more; 2 m or more if people wait on it |
| Highway shoulder | About 3 m on the outside, narrower beside the median |
| Clearance under a bridge | About 5 m |

Two checks catch most scale errors: a car is about 1.8 m wide, so it should leave roughly 0.6 m on each side in a 3 m
lane; and a person standing at the curb should look small next to a four-lane road.

If the game's cars handle loosely or the camera sits high, scale lanes up by 10 to 30% and scale the shoulders,
markings and intersections with them, so the proportions stay right.

## 3. Shape: curves, slopes and edges

- **Curves have a minimum radius for their speed.** From the standard formula `R = V² / (127 × (e + f))`, with R in
  meters, V in km/h, e the banking and f the side friction:

  | Speed | Smallest comfortable radius, 6% banking |
  |---|---|
  | 40 km/h (25 mph) | 45 m |
  | 55 km/h (35 mph) | 105 m |
  | 70 km/h (45 mph) | 200 m |
  | 100 km/h (60 mph) | 410 m |
  | 110 km/h (70 mph) | 620 m |

  An unbanked 40 km/h city street needs about 60 m. Anything tighter needs a warning sign, a lower speed or a corner.
- **Ease into curves.** A straight that snaps into a circular arc makes cars and cameras jerk. Use a spline whose
  curvature grows gradually, and bank the road gradually over the same stretch.
- **No road is flat across.** Two-way roads are highest in the middle and fall about 2% to each side, so water runs to the
  gutter. Curves on fast roads bank toward the inside.
- **Slopes are gentle.** Highways stay under about 5 to 6%; steep city streets reach 10 to 15%. Round off the top and
  bottom of every hill, or cars leave the ground and scrape their noses.
- **Roads follow the land.** Cut into hills and fill across dips; use a bridge or tunnel where the cut would be
  too deep. The terrain meets the road edge with a shoulder, verge or curb, never a gap or a floating slab.
- **Edges have parts.** In town: asphalt, gutter, curb, sidewalk, with drains along the gutter. In the country:
  asphalt, edge line, shoulder, grass or gravel, ditch.
- **Things to drive over or into look like it.** Mark speed bumps, put guardrails on drops and barriers in front of
  bridge piers.

## 4. Lines along the road

### What a line says

Two ideas cover almost every line. **Color says which way traffic beside it goes**, and **pattern says whether you may
cross it**.

| Pattern | Meaning |
|---|---|
| Broken | You may cross when it's safe |
| Solid | Don't cross, or crossing is discouraged |
| Double solid | Never cross |
| Solid beside broken | Only the side next to the broken line may cross |
| Short, closely spaced dots | This lane is about to end, exit or turn; or a guide through an intersection |

### United States style

| Line | Color | Pattern |
|---|---|---|
| Center, passing allowed | Yellow | Single broken |
| Center, passing banned one way | Yellow | Solid on the side that can't pass, broken on the other |
| Center, passing banned both ways | Yellow | Double solid |
| Center of a road with four or more lanes | Yellow | Double solid |
| Shared left-turn lane in the middle | Yellow | On each side, solid outside and broken toward the turn lane |
| Between lanes going the same way | White | Broken; solid near an intersection |
| Right edge | White | Solid |
| Left edge of a one-way or divided road | Yellow | Solid |
| Lane that is about to exit or end | White | Dotted, often wider |

The quick test: **yellow is always on the driver's left**. If a car in its correct lane has yellow on its right, the
line is the wrong color or the car is on the wrong side. The one exception is a car in a shared left-turn lane, which has
yellow on both sides.

### UK style

Every line above is white, including the center. Before a hazard or a junction the center line changes to longer marks
with shorter gaps, so **more paint means more danger**. Double solid white lines mean no crossing. Yellow lines sit along
the curb and are about parking: a double yellow line means no waiting at any time.

### Sizes

| Line | Width | Mark | Gap |
|---|---|---|---|
| US broken line | 0.10 to 0.15 m | 3 m (10 ft) | 9 m (30 ft) |
| US dotted lane line | 0.10 to 0.15 m, or wider | 0.9 m (3 ft) | 2.7 m (9 ft) |
| US dotted guide through an intersection | 0.10 to 0.15 m | 0.6 m (2 ft) | 0.6 to 1.8 m (2 to 6 ft) |
| UK center line, up to 40 mph | 0.10 or 0.15 m | 2 m | 4 m |
| UK center line, over 40 mph | 0.10 or 0.15 m | 3 m | 6 m |
| UK warning line, up to 40 mph | 0.10 or 0.15 m | 4 m | 2 m |
| UK warning line, over 40 mph | 0.10 or 0.15 m | 6 m | 3 m |
| UK lane line, up to 40 mph | 0.10 or 0.15 m | 1 m | 5 m |
| UK lane line, over 40 mph | 0.10 or 0.15 m | 2 m | 7 m |

A wide line is at least twice the normal width. Leave about one line width between the two lines of a double line.

Broken marks almost always look too short and too close together in games. A US mark is longer than most people guess: 3 m,
most of a small car's length, with a gap three times that.

### Where lines change

- **Lines stop at an intersection.** Center, lane and edge lines end at the stop line or crosswalk and start again on the
  far side. Only dotted guide lines cross the middle.
- **No passing on blind ground.** The center line turns solid before hill crests, bends, intersections, crossings and
  narrow bridges, well before the driver can't see far enough to pass.
- **Merges taper.** When a lane ends, its line changes to dots or stops, and the edge line slides across over a long
  taper (100 m or more on a fast road), with arrows and a sign before it.
- **Quiet streets often have no lines.** An unmarked residential street looks more real than one striped like a highway.

## 5. Markings across the road

| Marking | How it looks | Where |
|---|---|---|
| Stop line | Solid white bar, 0.3 to 0.6 m thick, across the approach lanes only | At a stop sign or traffic light, at least 1.2 m before the crosswalk |
| Yield line (US) | Row of white triangles pointing at the driver, base 0.3 to 0.6 m, height 1.5 times the base | At yield signs and roundabout entries |
| Give-way line (UK) | Double broken white line across the lane | Where a side road meets a main road |
| Crosswalk, two lines | Two white lines 0.15 to 0.6 m thick, at least 1.8 m apart | Signalled intersections |
| Crosswalk, bars | White bars parallel to traffic, 0.3 to 0.6 m wide with gaps of 0.3 to 1.5 m, no more than 2.5 times the bar | Busy or mid-block crossings, schools |
| Zebra crossing (UK) | Wide black and white stripes, zigzag lines on both approaches, a flashing amber globe on a striped pole at each side | Crossings without traffic lights |
| Lane arrows | White, stretched along the road | In turn lanes, at least two in a row |
| Words (`STOP`, `ONLY`, `SLOW`) | White, stretched along the road | Before the place they apply |
| Box junction (UK) | Yellow crisscross grid | Intersections and fire station exits that must stay clear |
| Parking bays | White lines | Along the curb and in parking lots |

- **The bars of a crosswalk run the same way the cars drive**, and people walk across them. Bars turned the other way are
  a common mistake. Place the bars between wheel paths if you can.
- **The stop line covers only the lanes that must stop**, from the center line to the curb, never the whole road.
- **A crosswalk connects two curb ramps.** It never ends at a full-height curb, a pole or a planter.
- **Arrows and words are stretched** to about 2.5 to 4 m long, so that they look normal from a driver's low angle. In a
  top-down game, use normal proportions.
- **Words read from the driver's side**, and US road words stacked over several lines put the first word nearest the
  driver.

## 6. Intersections

A four-way intersection with traffic lights, seen from above (US style, driving on the right):

```text
                    |        :  ||        |
                    |   in   :  ||  out   |
                    |   |    :  ||   ^    |
                    |   v    :  ||   |    |
                    |===========||        |   === stop line, approach lanes only
                    | # # # # # # # # # # |   # # crosswalk, curb to curb
   -----------------+                     +-----------------
     out  <--     #                         # ||  <-- in
   =============  #                         # ================
     in   -->  || #                         #     --> out
   -----------------+                     +-----------------
                    | # # # # # # # # # # |
                    |        ||===========|
                    |    |   ||  :   ^    |
                    |    v   ||  :   |    |
                    |  out   ||  :   in   |
```

The `||` in the north and south roads and the `=` rows in the east and west roads are the double center line; the `||`
beside an arrow in the east and west roads is a stop line; `:` is a lane line.

Order on each approach, from the driver's seat: lane line turns solid, turn arrows, stop line, gap, crosswalk, the open
middle, the far crosswalk, the far side's lanes.

- **Cross at close to a right angle.** Bend a road so that it meets the other at 75 to 90 degrees; sharp angles are hard to
  see around and hard to pave.
- **Corners are rounded.** City corners have a curb radius of about 3 to 4.5 m, which keeps turns slow. Use 9 m or more only
  where big trucks turn. Square corners make cars clip the curb.
- **Lanes line up.** A lane going straight arrives at a lane on the other side. A road never has more lanes going into a
  direction than leave it, unless an extra lane is marked as turn-only.
- **Turn lanes** go on the side they turn toward, 30 m or longer on a main road, and appear by widening the road or
  narrowing the median.
- **Keep corners clear.** No parked cars, trees or big signs within about 6 m of a crosswalk, so drivers and people can see
  each other. This also keeps AI drivers' sight checks simple.
- **Don't put everything at once.** Space signalled intersections 100 m or more apart, or one queue blocks the next.

Choosing the control:

| Control | Use it for |
|---|---|
| Nothing | Two quiet residential streets |
| Stop or yield on the side road | A small street meeting a bigger one |
| All-way stop (US) | Two similar streets with light traffic |
| Roundabout | Medium traffic, a town entrance, a landmark in the middle |
| Traffic lights | Busy roads, several lanes, many people crossing |
| Ramps and a bridge | Anything crossing a highway |

**Roundabouts:** everyone entering yields to traffic already inside. A single-lane one is about 30 to 45 m across, a mini
one 14 to 27 m, and one with two or more lanes about 45 m and up. Entries bend so that nobody can drive straight through at
speed; 25 to 40 km/h is right. Crosswalks sit about one car length back from the circle.

**Highway ramps:** exits and entries are on the outside lane, with a long lane to speed up or slow down in and a
painted triangle where the ramp splits. A diamond (four ramps to a crossing road) fits most maps; a cloverleaf needs a
lot of land.

## 7. Traffic lights: the hardware

- **Red is on top**, yellow in the middle, green at the bottom. In a horizontal light, red is on the left when driving on
  the right (the US order). Position matters as much as color for color-blind players, so never swap them.
- **Lenses are 0.3 m across** (0.2 m on some lights, mostly older or European). A three-light head is about 1 m tall and
  0.35 m wide, with a visor over each lens. Many have a dark backing plate that helps them stand out from the sky.
- **Only lit lenses glow.** Unlit ones are dark tinted glass, still faintly red, yellow or green.
- **Every approach sees at least two heads** for its main movement, so that a truck can't hide the only one.

| Placement | US style | UK and European style |
|---|---|---|
| Main heads | Beyond the intersection, 12 to 55 m past the stop line, on a mast arm or wire over the lanes | On a pole right at the stop line |
| Second head | Another over the lanes or on a far-side pole, at least 2.4 m from the first | On the far side, or overhead on wide roads |
| Height over the road | Bottom at least 4.6 m, top at most about 7.8 m | High enough for trucks |
| Height on a pole | Bottom 2.4 to 5.8 m above the ground | Similar |

- **Each head faces its own traffic.** A driver should not see the crossing road's light clearly. Aim heads back along
  the approach and let the visors hide the rest.
- **Arrows are for turns.** A green arrow means the turn is protected: nothing else crosses its path. A round green
  means turn when there is a gap.
- **Pedestrian heads** face across the road from the far curb, with the bottom 2.1 to 3 m above the sidewalk. US ones show a white
  walking person and an orange raised hand, with a countdown; most of the world uses a green and a red person.
- **Push buttons** are about 1.1 m high, on a pole beside the curb ramp and within easy reach.
- **The rest of the kit:** a metal control cabinet on one corner, poles that also carry street lights and street names,
  detector loops cut into the asphalt before the stop line as thin dark rectangles, and cameras.

## 8. Traffic lights: timing and logic

### The rules

1. **Two movements whose paths cross are never green together.** The one normal exception is a turn that must yield, to
   oncoming cars or to people crossing.
2. **One controller runs the whole intersection.** Never let each light run its own timer; they drift apart, and sooner
   or later both roads are green.
3. **Green always goes to yellow, then red.** It never jumps straight to red.
4. **After red there is a short time when everything is red**, so that the last cars clear the middle.
5. **People get enough time to cross.** Once the walk sign ends, whoever has started can still finish.

### How long each part lasts

| Part | Time |
|---|---|
| Green, main road | 20 to 60 s |
| Green, side road | 10 to 30 s |
| Protected turn arrow | 5 to 15 s |
| Yellow | 3 to 6 s in the US, longer on faster roads; always 3 s in the UK |
| All red | 1 to 3 s |
| Red and amber together (UK) | 2 s |
| Walk sign | 7 s or more, 4 s at the least |
| Flashing hand and countdown | Road width divided by 1.07 m/s (14 m takes 13 s) |
| Steady hand before cross traffic starts | At least 2 s; yellow and all red count |
| Whole cycle | 60 to 120 s |

Yellow by speed, for a driver who takes 1 s to react and brakes at 3 m/s²:

| Speed | Yellow |
|---|---|
| 40 km/h (25 mph) | 3 s |
| 55 km/h (35 mph) | 3.6 s |
| 70 km/h (45 mph) | 4.3 s |
| 90 km/h (55 mph) | 5.2 s |

Real cycles are slow for a game. Shorten the greens (a 30 to 45 s cycle suits an action game), but keep yellow and all red at
their real lengths, since players and AI need that time to react and clear.

### Phases

A phase is a set of movements that can go together. Most intersections need two to four:

| Phase | Cars | People crossing |
|---|---|---|
| 1 | North and south turning left on arrows (only if busy) | Nobody |
| 2 | North and south, straight and right | Across the east and west roads |
| 3 | East and west turning left on arrows (only if busy) | Nobody |
| 4 | East and west, straight and right | Across the north and south roads |

People walk **alongside** the traffic that has the green, not in front of it. Turning cars yield to them.

### Code to start from

The state is worked out from the clock instead of stored. Every player in a multiplayer game then sees the same light, saves
need nothing extra, and lights that were out of view are right when they come back.

```js
// Times in seconds. Anything not in the current phase is red, or "stop" for people.
const PLAN = {
  yellow: 3.6,
  allRed: 2,
  clear: 13, // crossing width in meters / 1.07
  phases: [
    { cars: ['north-left', 'south-left'], people: [], green: 8 },
    { cars: ['north', 'south'], people: ['east-road', 'west-road'], green: 25 },
    { cars: ['east', 'west'], people: ['north-road', 'south-road'], green: 20 }, // at least 7 + clear
  ],
};

function signalAt(plan, seconds) {
  const lengths = plan.phases.map((p) => p.green + plan.yellow + plan.allRed);
  const cycle = lengths.reduce((a, b) => a + b, 0);
  let t = ((seconds % cycle) + cycle) % cycle;
  let i = 0;
  while (i < lengths.length - 1 && t >= lengths[i]) t -= lengths[i++];
  const { cars, people, green } = plan.phases[i];
  const left = green - t; // green time remaining
  const crossing = people.length > 0 && left > 0;
  return {
    cars, // the movements this color applies to
    carLight: left > 0 ? 'green' : left > -plan.yellow ? 'yellow' : 'red',
    people, // the roads that can be crossed
    walk: !crossing ? 'stop' : left > plan.clear ? 'walk' : 'flash',
    countdown: crossing && left <= plan.clear ? Math.ceil(left) : null,
  };
}
```

- **Green wave:** along a main road, give each intersection the same cycle length and start it later by the driving time from the
  previous one: `signalAt(plan, seconds - distance / speed)`. Cars at the speed limit then meet green after green.
- **UK sequence:** show red and amber together for the last 2 s of red before a movement's green.
- **Sensors:** a side road can stay red until a car waits on its detector or a person presses the button. Keep that
  request in the shared game state, since the clock alone no longer decides.
- **Night or power cut:** flashing yellow on the main road and flashing red on the side road, or all dark. Everyone then
  treats dark or flashing red lights as a stop sign.
- **Emergency vehicles:** finish yellow and all red as normal, then hold green for their direction.

### Lights as gameplay

- Hacking or shooting a controller to turn every light red, or to cause a crash. A light turned green in both directions
  is a clear sign of sabotage only if the normal lights never do it.
- Red lights that hold a target's car for a planned number of seconds.
- Penalties for running a red: a camera flash, a fine, police attention. Judge it by whether the front of the car crosses
  the stop line while the light is red; a car already past it may finish.
- Crosswalk timing as a rhythm or dodging challenge.

## 9. Traffic that obeys the road

- **Lanes are data, not paint.** Store each lane as a directed path with its width, speed limit, allowed turns, which lanes it
  may change into, and the light or sign at its end. Make the painted lines from the same data, so they can never disagree.
- **Stop at the line.** The front bumper stops 0.5 to 1 m before the stop line, and queued cars leave about 2 m between them.
- **Yellow means stop if you can.** Stop when the distance to the line is more than `v × 1 + v² / 6` (v in m/s, 1 s to react,
  braking at 3 m/s²); otherwise keep going. With the yellow times above, no car is caught in between.
- **Queues start one by one.** Each driver sets off about 1 s after the car in front. A whole row moving off
  together looks fake.
- **Don't block the box.** A car enters only when there is room for it on the far side. This prevents most gridlock.
- **Yield properly:** turning cars wait for oncoming cars and for people on the crosswalk; stop-sign drivers go in the order they
  arrived; roundabout drivers yield to the circle.
- **Slow for curves** using the radius table in section 3, and brake before the curve rather than in it.
- **People cross at crosswalks**, start only on the walk sign and stay off the road otherwise, apart from the odd
  jaywalker. They look before stepping out.
- **Have a way out of a jam.** If a car hasn't moved for a minute without a red light, reroute it, or remove it when no player
  can see it. Never spawn or remove cars in view.

## 10. Signs and street furniture

- **Signs stand on the driver's side of the road**, facing traffic, just outside the curb or shoulder: about 2.1 m to the
  bottom of the sign in town and 1.5 m in the country. Highway signs hang over the lanes.
- **Shapes carry meaning.** Red octagon: stop. Triangle pointing down: yield. In the US, yellow diamond: warning, and white
  rectangle: rule. In Europe, red-edged triangle: warning; red-edged circle: ban; blue circle: instruction.
- **A sign comes before what it warns about**, by several seconds of driving.
- **Speed limit signs** follow every change of limit, in the country's units (mph in the US and UK, km/h almost
  everywhere else).
- **Street lights** stand every 25 to 50 m, 8 to 12 m tall on main roads and 4 to 6 m on small streets, on one side of a
  narrow road and both sides of a wide one. The lit pools nearly meet.
- **Drains** sit in the gutter at low points and just before crosswalks. **Manholes** sit in the lanes, flush with the
  road. **Hydrants** stand by the curb with no parking beside them.
- **Roadworks** need a sign, a taper of cones or drums, a barrier, and new temporary lines where traffic is moved over.

## 11. Building it in a game

- **Make roads from splines.** Sweep a cross-section (lanes, gutter, curb, sidewalk) along a curve. Build intersections as
  separate pieces that the splines plug into. A grid of modular tiles also works for a city with straight streets; make every
  tile use the same lane width and curb height so that the lines meet.
- **Lay the texture along the road**, not in world directions, so that wheel tracks and cracks follow the curve. Keep the same scale
  in meters on straights and curves.
- **Paint lines as decals or as a separate mask**, not in the asphalt texture. One asphalt then serves every road, and the
  lines stay sharp and can be worn separately. Measure broken lines by distance along the curve, so that marks don't stretch
  on bends.
- **Stop lines flickering.** Paint drawn on the same plane as the road flickers at a distance (z-fighting). Use the
  engine's decals or a depth bias (polygon offset); if you raise the mesh instead, 5 to 10 mm is enough near the camera
  but may still flicker far away.
- **Keep lines visible far off.** Thin lines shimmer or vanish. Use mipmaps, high anisotropic filtering (8x or more) and
  anti-aliasing.
- **Wear the paint where wheels go**, most of all at stop lines, crosswalks and turn arrows. Paint is a little raised, chipped and
  gray, never pure white. It shines back in headlights at night.
- **Make lights glow without lighting everything.** An emissive lens plus bloom is enough for most lights. Add a real light only to
  the few nearest at night, for the colored reflection on wet asphalt.
- **Use instancing** for poles, signs, cones and signal heads. One controller sets the colors of all the heads at its
  intersection.
- **Collision:** the curb is a low step that a wheel can climb. Road pieces join without lips, which make cars bounce. Signs and
  small poles can break away; signal poles and barriers don't.
- **Never use color alone.** Position, arrows, countdowns and sounds carry the same message. A crossing that ticks slowly on stop and
  quickly on walk helps everyone.

## 12. Finding the assets

Search [Party Assets](https://partyassets.dancepartygames.com) with `q=`, for example
`GET /api/search?q=traffic light&commercial=1&format=glb`. Each of these returned results when this guide was written:

- **Road pieces:** `road`, `modular road`, `road tile`, `highway`, `intersection`, `crossroads`, `roundabout`, `cul-de-sac`,
  `overpass`, `bridge`, `tunnel`, `dirt road`, `curb`, `sidewalk`, `median`, `crosswalk`
- **Signals:** `traffic light`, `pedestrian light`, `pedestrian signal`, `railroad crossing`, `speed camera`, `utility box`
- **Signs:** `road sign`, `stop sign`, `yield sign`, `speed limit sign`, `street sign`, `highway sign`
- **Barriers and roadworks:** `guardrail`, `jersey barrier`, `traffic barrier`, `bollard`, `traffic cone`, `traffic drum`
- **Street furniture:** `street light`, `utility pole`, `manhole`, `storm drain`, `fire hydrant`, `parking meter`, `bus stop`,
  `speed bump`
- **Textures** (`/api/assets/search`): `asphalt`, `road lines`, `manhole`, `concrete`, `paving stones`, `tactile paving`,
  `cobblestone`, `gravel`, `leaking` (stains)
- **Sounds** (`/api/sounds/search`): `traffic`, `highway traffic`, `car pass by`, `car horn`, `tire screech`, `siren`,
  `crosswalk`, `railroad crossing bell`

Before using a road or signal model, check it against this guide: lane width in meters, line colors for the game's country, red on
top, and lenses that are separate materials so that each can be lit. Painted lines that come baked into a model are the usual
problem; pick one with plain asphalt and add your own.

## 13. Checks before shipping

**Look at the map from above:**

- [ ] One country's rules everywhere: driving side, line colors, signal positions.
- [ ] Lane widths match the road type, and cars fit with room on both sides.
- [ ] Every line between opposing traffic is the right color, and lines stop at intersections.
- [ ] Center lines are solid at crests, bends and intersections.
- [ ] Stop lines cover only the approach lanes, before the crosswalk. Crosswalk bars run the way cars drive.
- [ ] Every lane that enters an intersection has somewhere to go.

**Drive it at the speed limit, day and night:**

- [ ] No jerks at curve starts, no bumps at joints, no launches over crests.
- [ ] No flickering or shimmering paint, and lines are readable far ahead.
- [ ] Lights are visible in time to stop, and only your own direction's light is clear to you.

**Watch one intersection for three full cycles:**

- [ ] Crossing directions are never green together, and there is an all-red moment between them.
- [ ] Every green passes through yellow. People can finish crossing.
- [ ] Cars stop behind the line, start one by one, and don't block the middle.
- [ ] Turning cars yield to people and to oncoming traffic.
- [ ] Nothing depends on telling red from green by color alone.

The light logic can be tested without looking: step the clock through a whole cycle and fail if two conflicting movements are ever
green or yellow together, if a green is not followed by yellow, or if a walk time is under 7 seconds.

## 14. Sources

Checked in December 2026:

- US lines, crosswalks, signal placement and timing: the
  [Manual on Uniform Traffic Control Devices, 11th edition](https://mutcd.fhwa.dot.gov/), parts 3 and 4.
- UK lines: [Traffic Signs Manual, chapter 5](https://assets.publishing.service.gov.uk/media/5c4ace6ded915d38a0611abc/traffic-signs-manual-chapter-05.pdf).
- UK light sequence and times: the
  [Highway Code](https://www.gov.uk/guidance/the-highway-code/light-signals-controlling-traffic) and the
  [Traffic Signs Regulations 2016, schedule 14](https://www.legislation.gov.uk/uksi/2016/362/schedule/14/made).
- City corners and lanes: the [NACTO Urban Street Design Guide](https://nacto.org/publication/urban-street-design-guide/).

Curve radii and yellow times are worked out from the standard engineering formulas. Sizes with "about" and the ranges in
sections 2, 3, 6 and 10 that these sources don't cover are typical values for games, not legal standards. Don't use this guide to design a
real road.
