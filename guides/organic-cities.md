# Cities that don't follow a grid

How rivers, hills, coasts, canals, old walls and footpaths bend a city's streets, how blocks and buildings fit the
result, and how to build one for a game. A city that isn't a grid isn't random. Nearly every bend has a cause the
player can see or guess, and copying the causes gives a believable map where random wiggles don't.

This guide is the street-plan companion to [City zones and their models](city-zones.md), which says what goes in each
part of a city. It is an idea bank, not a requirement. Lane markings, signs and signals are out of scope here.

## Contents

- [What real cities show](#what-real-cities-show)
- [What bends a street plan](#what-bends-a-street-plan)
- [Rivers](#rivers)
- [Hills](#hills)
- [Coasts and harbours](#coasts-and-harbours)
- [Canals and islands](#canals-and-islands)
- [Walls, rings and spokes](#walls-rings-and-spokes)
- [Lanes and dead ends](#lanes-and-dead-ends)
- [Bent grids and planned curves](#bent-grids-and-planned-curves)
- [Seams between patterns](#seams-between-patterns)
- [Fitting buildings to irregular blocks](#fitting-buildings-to-irregular-blocks)
- [Building one, step by step](#building-one-step-by-step)
- [What each pattern gives a game](#what-each-pattern-gives-a-game)
- [Checks](#checks)
- [Models to search for](#models-to-search-for)
- [Sources](#sources)

## What real cities show

![Street maps of nine city centres at the same scale: Chicago's single grid, Paris around the Seine and its islands, Vienna's old core inside a ring road, Amsterdam's canal arcs, New Orleans' grids fanned round a river bend, Pittsburgh's flat riverside grid with contour streets above, Rome's core in a bend of the Tiber, Venice's islands and footways, and the lanes and dead ends of Fez](https://raw.githubusercontent.com/kriogenx0/game-rules/main/guides/images/organic-cities-maps.png)

*Each map is 2.5 km across, north up; the red bar is 500 m. Map data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright) (ODbL).*

The same 2.5 km squares, measured from OpenStreetMap in December 2026:

| City | Follows one grid (0 to 1) | Typical street between junctions | Four-way junctions | Dead ends |
|---|---|---|---|---|
| Chicago (for comparison) | 0.91 | 97 m | 51% | 6% |
| Pittsburgh, south bank | 0.46 | 83 m | 31% | 16% |
| New Orleans, uptown | 0.40 | 100 m | 83% | 0% |
| Paris, around the islands | 0.26 | 47 m | 52% | 4% |
| Rome, river bend | 0.07 | 47 m | 35% | 14% |
| Amsterdam, canal ring | 0.06 | 47 m | 45% | 8% |
| Vienna, old town and ring | 0.05 | 63 m | 27% | 10% |
| Venice (footways included) | 0.02 | 17 m | 26% | 20% |
| Fez, old medina (footways included) | 0.02 | 27 m | 11% | 24% |

Treat the figures as a guide to proportion, not exact values: divided roads and mapped paths add short pieces.

What to take from it:

- **Old centres are fine-grained.** Junctions come every 45 to 65 m, against about 100 m in the two American grids.
  Where people only walk, it drops to 15 to 30 m. Scaling a grid's block size onto a medieval centre is the most common mistake.
- **Not a grid doesn't mean few crossroads.** New Orleans has more four-way junctions than Chicago's sample. Its blocks
  are ordinary; only their direction turns with the river.
- **Real streets are nearly straight.** Even in Venice and Fez, streets are only about 10% longer than a straight line
  between junctions. The irregularity is in the angles and the junctions, not in wavy roads.
- **A city can score low without being old.** In a study of 100 cities, the least ordered street directions were in
  Charlotte (0.002), just ahead of São Paulo and Rome. Suburban loops are as gridless as medieval lanes, and look nothing like them.

## What bends a street plan

| Cause | What it does to the streets | Example |
|---|---|---|
| River | Streets run along it or straight at it; the pattern turns with every bend | Paris, Rome, New Orleans |
| Hills | Streets climb at a slant or follow the contours, joined by stairs | Pittsburgh |
| Coast or harbour | Streets run back from the quays; the shore is one long edge | Port cities |
| Canals | Parallel strips of water, quay and houses, with short cross streets | Amsterdam |
| Islands | Each island has its own small network, joined at a few bridges | Venice |
| Old walls | A ring road where the wall stood; gates become the start of the main roads | Vienna |
| Property lines | Each farm or estate gets its own grid, clashing at the old boundary | New Orleans |
| Walking and family plots | Narrow lanes branching into dead ends | Fez |
| A plan drawn over an old city | Long straight avenues that slice blocks into wedges | Paris |
| Railways | A hard edge with few crossings; streets stop dead on both sides | Most industrial cities |

Pick one main cause and one or two lesser ones for a map. A city with all of them reads as noise.

## Rivers

### How the streets respond

Near a river, streets do one of two things: follow the bank or head straight for the water. Counting street length within
15 degrees of either direction (33% would be chance):

| City | Within 300 m of the river | 300 to 700 m | Beyond 700 m |
|---|---|---|---|
| Pittsburgh, south bank | 93% | 92% | 49% |
| Prague | 76% | 43% | 25% |
| Paris | 72% | 63% | 56% |
| Vienna (Danube Canal and river Wien) | 64% | 50% | 40% |
| Rome | 56% | 28% | 28% |

So the river is the strongest rule on the map for the first 300 m, then it fades. A hill, a wall or another grid takes
over beyond that. Paris holds on longest, probably because its later avenues were lined up with the river too.

It doesn't happen by itself, though. In Fez the figure is 36% within 300 m, barely above chance: its small stream never set the
plan, and the lanes follow houses and slopes instead. A river has to be big enough, or useful enough, to be worth facing.

### The shape of the river

- **The outside of a bend** has the fast, deep water and a steep or cliffed bank. Put the quays, deep docks, a fortress
  or a cliff-top street here.
- **The inside of a bend** is shallow with a gentle, sandy slope. Put the landing beach, low meadows, parks, later
  housing and floods here.
- **A tight bend** nearly surrounds the land inside it, so it needs a wall on one side only. That makes it a natural
  old town.
- **An island** splits the river into two easier crossings, so the oldest bridge often uses it.
- **Where two rivers meet** gives a pointed tip: a fort first, then a downtown squeezed into a triangle.
- **Side streams** become crooked streets when they are buried. One street that winds for no visible reason, in a
  district of straight ones, tells that story well.

### Bridges

Road bridges measured over the main reach in each centre:

| River and city | Typical width | Typical gap between road bridges | Range |
|---|---|---|---|
| Tiber, Rome | 80 m | 510 m | 180 m to 2.1 km |
| Arno, Florence | 90 m | 750 m | 280 m to 1.0 km |
| Seine, Paris | 140 m | 670 m | 130 to 970 m |
| Vltava, Prague | 160 m | 760 m | 310 m to 2.6 km |
| Thames, London | 250 m | 900 m | 430 m to 2.2 km |
| Danube, Budapest | 360 m | 990 m | 720 m to 1.2 km |

- **Wider river, fewer bridges.** Bridges are close in the centre and thin out toward the edges.
- **Bridges make the main roads.** The street leading to the oldest bridge is the oldest and busiest one, with the
  market near its end. Roads on both banks bend to reach a bridge rather than meeting the river at random.
- **Cross at close to a right angle,** at a narrow point or an island, and land on ground high enough for boats to
  pass beneath. Long approach ramps on low banks leave space for arches, markets and hiding places.
- **The two banks differ.** One is older, denser or richer; the other came later. Don't mirror them.

### From the water back

1. River, with stairs, slipways and moorings down to the water.
2. Quay or embankment: a wall, a railing and often a road or promenade on top. On natural banks, a floodplain of parks,
   sheds and sports fields instead.
3. A front row of the city's best or oldest buildings facing the water: warehouses in a port, mansions on a promenade.
4. A first street parallel to the bank, one block back, usually the real shopping street.
5. Short lanes running down to the water every 40 to 80 m, giving glimpses of it.
6. Beyond a few blocks, the ordinary street pattern.

Keep important buildings above the flood line. High-water marks, raised doorsteps and flood gates show the river matters.

## Hills

- **Set a steepest street and hold to it.** About 10% is comfortable for traffic, 15 to 20% is a steep city street, and
  the world's steepest residential street is about 35%. Beyond what your vehicles can climb, use stairs.
- **Slanting across a slope makes it gentler.** A street's grade is the slope of the ground times the sine of its angle
  to the contour line. On a 30% hillside, a 10% street runs about 19 degrees off the contour.
- **Main roads follow the valley floor, the ridge line or a long slant.** Hairpins appear only where there's no room to
  slant, and each needs a flat, wide turn.
- **Local streets follow the contours,** stacked like shelves 30 to 60 m apart, with few links between them. That makes
  long, thin blocks.
- **Stairs are the short cut.** Pittsburgh has over 700 public stairways, some of them official streets with names and
  house numbers. They let someone on foot beat a car.
- **Buildings step with the slope.** The uphill side has a door at street level and the downhill side shows one to three
  more floors. Give each building a base that reaches the ground, never a floating corner.
- **Retaining walls hold every level cut.** Vary their height and material, and add drains, plants and stairs.
- **A grid on a hill is a choice too.** Streets that ignore the slope give steep crests, blind summits and long views.
  Flat land at the bottom often keeps its grid while the hillside above doesn't, as in Pittsburgh.

## Coasts and harbours

- The shore is an edge, so streets fan inland from the harbour instead of crossing it. The main road runs parallel to the
  coast, just behind the port.
- A sheltered bay holds the old port. Piers and quays point at deep water, and a lighthouse and breakwater mark the
  entrance.
- Reclaimed land in front of the old shoreline is flat, with large blocks and straight streets. The old shoreline
  survives as a curving street some blocks inland.
- A fort or church stands on the headland, a landmark from land and sea.
- Beaches bring a long, thin strip: promenade, hotels, one road, then ordinary streets.

## Canals and islands

- **Canal ring.** Repeat one strip: houses, quay, water, quay, houses, gardens. Curve the strips round the old centre in
  straight pieces with a corner between them, as Amsterdam does, rather than one smooth arc. Its Keizersgracht canal is
  about 28 m wide, and the standard plot there was 30 local feet wide (about 8.5 m) and several times as deep, so fronts
  are narrow and tall.
- **Radial streets** cut across the rings at a slight fan, with a bridge at each canal. Shops go on the cross streets, large
  houses on the canals.
- **Island city.** Give each island a square with a well and a church, lanes leading off it, and one or two bridges to each
  neighbour. In Venice lanes range from about half a metre to 6 m wide, many end at the water, and the Grand Canal (30 to 90 m
  wide, 3.8 km long) has only four bridges.
- **Two networks.** Boats and walkers use different routes that cross only at bridges. Give buildings a water door and a
  street door.
- Bridges between canal streets rise in the middle to let boats under, so they hide what's on the other side until the top.

## Walls, rings and spokes

- **Inside the old wall:** small blocks, irregular streets, the main square and the largest church. The streets that
  reach the old gates are the longest and widest.
- **The wall line** becomes a ring road when the wall comes down. The open ground kept clear in front of it leaves room for
  parks, a theatre, a parliament and other grand buildings. In Vienna that ground was up to about 500 m wide, and the
  boulevard is 5.3 km long.
- **Outside:** roads spread from the gates like spokes. Villages along them are swallowed as the city grows, each
  leaving a small knot of crooked streets.
- **Partial walls are better than whole ones** in a modern setting: a gate standing alone in a square, a stretch of wall
  behind a car park, a tower built into a house.
- **Grand avenues** cut later run straight from one monument to another, through the old streets. They leave wedge blocks
  and sudden changes of scale: one step off the avenue is a lane 5 m wide.

## Lanes and dead ends

- Streets come in three levels: a few through routes lined with shops, quarter streets off them, and private dead ends
  serving a handful of houses.
- As a guide to widths in a medina: under 3 m for walkers only, 2 to 5 m for carts and small vehicles, over 5 m for
  traffic.
- Houses face inward to a courtyard. Street walls are nearly blank, with one plain door, so shops, arches, fountains and
  light do the work of making places recognisable.
- Lanes bend at house corners, not in curves. Rooms bridge over them, making short tunnels.
- Give the player a rule that always works, such as "downhill leads to the river" or "wider means closer to the market".
- Informal hillside settlements work the same way, with stairs in place of many of the lanes.

## Bent grids and planned curves

- **Fanned grid.** Where farms once ran back from a river in long strips, each strip became its own small grid at right
  angles to the bank. Round a bend, the strips spread out on the outside and pinch together on the inside. In New Orleans
  that left wedge-shaped blocks, and avenues that turn slightly at each old farm boundary. This is the cheapest natural-looking layout to build:
  ordinary blocks, turned a few degrees at a time.
- **Planned curves.** Nineteenth-century garden suburbs such as Riverside, Illinois drew curving streets on purpose, following the
  river and the lie of the land, with shared greens in the leftover corners. The curves are long and gentle, and all the streets connect.
- **Loops and dead ends.** Later suburbs hang loops and cul-de-sacs off a few collector roads. They're quiet to live in and
  a trap in a chase.

## Seams between patterns

Most cities are several patterns side by side, and the joins are where they look real.

- Give each district one pattern and one direction, then let them collide along something: an old wall, a farm boundary, a
  railway, a park, a stream or a main road.
- At a seam, streets jog sideways, meet at three-way junctions, or stop. A few main roads carry on through.
- The leftover triangles become small squares, a monument, a wedge-shaped building, a petrol station or a few trees.
- Railways and motorways cut streets that used to be joined. The same street carries on, with the same name, on the far side.

## Fitting buildings to irregular blocks

- **The front wall follows the street; the side walls stay square to it.** Any awkward angle goes to the back of the plot
  or a corner, where it isn't seen. Rooms and floors stay level and square.
- **Rows of straight buildings make curved streets.** Each front is flat and turns a little from the last. The turn in
  degrees is about 57 × building width ÷ curve radius: a 10 m house on a 100 m curve turns 6 degrees.
- **Mind the wedge between them.** On the outside of the curve, fronts touch and backs spread by depth × width ÷ radius:
  1 m for that house at 10 m deep. Fill it with a wall or a side extension. On the inside, backs would collide, so leave the
  gaps at the front, use shallower buildings or taper them.
- **Sharp corners get special buildings.** Below about 60 degrees, cut the tip off, round it, or make it a landmark with a
  tower and the entrance at the point. Below about 30 degrees, leave it as a small open space.
- **Build round the edge of the block and leave the middle open** for courtyards, gardens, workshops and passages. The
  irregular shape ends up in the courtyard.
- **Keep a street wall in old districts.** Heights vary by a floor or so and fronts shift by a few centimetres, but there are no
  random gaps. Loose spacing belongs to suburbs.
- **Vary by plot.** Old plots are narrow (5 to 9 m) and deep. A wide building takes up several and still lines up with its neighbours.
- **Keep walls square even when streets aren't.** Buildings are the one place for right angles. Banks, cliffs, streams and paths around them stay irregular.

## Building one, step by step

1. **Make the ground first.** Terrain, river and coast, with the flood line marked. Everything after this depends on it.
2. **Find the reason for the city.** Mark the crossing, harbour, hilltop or crossroads where it began. Put the first market there.
3. **Draw the old roads** from that point to the map's edges, along the easiest ground, through the gates and over the oldest bridge.
4. **Place the wall line,** if there was one, and turn it into a ring road, or keep it.
5. **Split the rest into districts** along those lines, and give each a pattern, a direction, a block size and an age.
6. **Fill each district's streets.** By hand, trace them. In code, give every point a preferred direction and grow streets along it:
   - Near water, the direction is that of the nearest bank. On slopes, it is the contour. Round a square or a gate,
     it is a circle. Elsewhere, it is the district's own grid.
   - Blend these by distance. Let the bank dominate for about 300 m, then fade.
   - Trace streets along that direction and at right angles to it, keeping the district's spacing. Major roads first, then
     minor ones inside each area they enclose.
   - This is the tensor field method in the sources. It handles rivers, contours, grids and spokes in one system.
7. **Tidy the junctions.** Merge those closer than about 10 m, remove angles under 30 degrees, join near-misses, and break long
   four-way alignments in old districts into offset three-way ones.
8. **Add bridges and stairs** where two parts are close in a straight line but far apart by road.
9. **Cut blocks into plots,** each with a side on a street, then place buildings as above.
10. **Put a landmark at the end of the main views:** where a street bends, at each bridgehead and on each hilltop.
11. **Walk it at eye level** and move whatever looks wrong. A plan that looks good from above can be dull on the ground.

Use the same seed for the same city, so the map can be rebuilt, and keep hand-made changes separate from the generated ones.

## What each pattern gives a game

| Pattern | Good for | Watch for |
|---|---|---|
| River city | Bridges as choke points and goals, boat chases, two rival sides, easy bearings | Long detours; give a ferry, tunnel or swimming route |
| Hill city | Height, shortcuts on foot, long views, rooftop routes | Vehicle grip, stairs for AI, hidden enemies above |
| Canal or island city | Two route networks, stealth by water, small distinct districts | Dead ends at the water; falling in must be recoverable |
| Ring and spokes | Clear centre, driving loops, districts by age | The centre gets crowded; the edge is far to walk |
| Lanes and dead ends | Stealth, ambush, escape, exploring | Getting lost, cramped cameras, traffic that can't fit |
| Bent grid | Fast driving, cheap modular blocks, gentle variety | Can feel uniform; add landmarks at the bends |

- **Bends control what's seen.** A street that turns every 50 to 100 m limits sight lines, creates surprise and hides loading and
  distant detail. Straight streets need more drawn at once.
- **Players need bearings.** A grid gives them for free. Here, use the river, the slope, a tall landmark and distinct
  districts, and check that one of them is in view from most junctions.
- **Vehicles and AI follow the streets, not a square grid of cells.** Test turning circles at sharp corners, the width of the narrowest
  lane, stairs and hairpins.
- **Loops beat dead ends** in a chase. Give most dead ends a door, ladder, wall to climb or boat.

## Checks

- Every curve has a visible cause: water, slope, wall, old road or railway.
- Within 300 m of a river, most streets run along it or straight to it.
- Old districts have junctions every 45 to 65 m, and no block is copied from the modern grid next door.
- Bridges are 500 m to 1 km apart in the centre, meet real main roads at both ends, and clear the boats below.
- No street is steeper than the limit you set, and no building floats or sinks on a slope.
- No river runs uphill, and none has the same width and the same bank on both sides all the way.
- No thin wedges between buildings that a player or camera can get stuck in.
- From above, districts are recognisable without labels. On the ground, a new player can walk from the edge to the centre without a map.

## Models to search for

Names to search on [Party Assets](https://partyassets.dancepartygames.com) with `q=`, for example `GET /api/search?q=stone bridge&commercial=1`.
All returned results when this guide was written; check each one's license and scale.

- **Crossings:** stone bridge, arch bridge, footbridge, canal bridge, drawbridge, suspension bridge, viaduct, tunnel
- **Water's edge:** quay, embankment, pier, dock, sea wall, breakwater, lighthouse, riverbank, weir, water mill, mooring post, bollard, railing
- **Boats:** river boat, barge, houseboat, gondola
- **Slopes:** retaining wall, stone stairs, terrace, funicular, cable car, hillside house, stilt house
- **Old city:** city wall, city gate, tower, archway, courtyard, half timbered house, townhouse, canal house
- **Corners and seams:** corner building, flatiron building, obelisk, roundabout, tram

Prefer modular or narrow buildings: a wide model can't follow a curve, while a 6 to 10 m one can.

## Sources

- Street measurements and maps: [OpenStreetMap](https://www.openstreetmap.org/copyright), December 2026. The grid score uses the formula in the next source.
- Street order in 100 cities: Geoff Boeing, [Urban Spatial Order](https://arxiv.org/abs/1808.00600) (2019).
- Fanned grids and farm strips: Richard Campanella, [Straight Streets in a Curvaceous Crescent](https://richcampanella.com/wp-content/uploads/2020/02/Journal-of-Planning-History_Straight-Streets-in-a-Curvaceous-Crescent_Campanella.pdf) (2018).
- Generating streets from direction fields: Chen, Esch, Wonka, Müller and Zhang, [Interactive Procedural Street Modeling](https://www2.cs.uh.edu/~chengu/Publications/streetModeling/street_modeling.html) (2008).
- River bends: [Cut bank](https://en.wikipedia.org/wiki/Cut_bank) and [Point bar](https://en.wikipedia.org/wiki/Point_bar).
- Steep streets: [List of steepest roads and streets](https://en.wikipedia.org/wiki/List_of_steepest_roads_and_streets) and [Steps of Pittsburgh](https://en.wikipedia.org/wiki/Steps_of_Pittsburgh).
- Rings: [Vienna Ring Road](https://en.wikipedia.org/wiki/Ringstrasse) and its [history](https://www.visitingvienna.com/culture/history-of-the-ringstrassen).
- Canals: [Amsterdam in UNESCO's Urban Heritage Atlas](https://whc.unesco.org/en/urban-heritage-atlas/Amsterdam/), [Keizersgracht](https://en.wikipedia.org/wiki/Keizersgracht), [Grand Canal](https://en.wikipedia.org/wiki/Grand_Canal_(Venice)) and [Venice in numbers](https://www.casavio.com/en/blog/numbers-of-venice/).
- Medina lane widths: [medina accessibility guide](https://issuu.com/pnowb/docs/ud4_medinaaccessibility_en).
- Planned curves: [Riverside, Illinois](https://www.nps.gov/places/riverside.htm).

The spacings, angles and limits with no source beside them (junction clean-up, corner angles, shelf spacing, lane spacing)
are starting points from general practice. Adjust them to the game's scale and speed.
