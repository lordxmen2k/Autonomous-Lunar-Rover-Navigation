Title: Autonomous Lunar Rover Navigation: Vision-Based Route Planning, Obstacle Avoidance, and a Buildable Prototype Platform

Creator: Gerald Enrique Nelson Mc Kenzie
Publisher: Tico Internet LLC
Edition: 2026 First Edition
License: Apache License 2.0
DOI: 10.5281/zenodo.24750531

The Moon has no GPS, no atmosphere, and no second chance. A rover there must see the ground ahead, decide what it can cross, and refuse the terrain it cannot leave, with nobody at the controls.

This book builds that machine from first principles and ends with a prototype that can actually be built. It begins with the physics of lunar regolith, which is not sand, and with the numbers that decide whether a route is possible: the Bekker parameters of the soil, the slip of a wheel on it, and the energy a traverse actually costs. The soil term is the one that dominates, and it is the reason a route optimised on Earth is wrong on the Moon.

It then takes the perception stack from photons to traversability, including the metric problem that monocular vision cannot solve, the reason a rolling shutter destroys a stereo baseline, and the shadow veto that stops a rover from driving into a crater it cannot see. The planning stack follows, from the cost map to the local planner's veto, and the book settles what "the most efficient route" means in joules per metre rather than in metres.

The platform decision is made on measurements. Every rover that has driven on the Moon has been wheeled, and the cost of transport of Opportunity, 1.38, sits against 3.3 to 6.98 for the legged systems in the same comparative study. The book then takes the opposing case seriously: what a legged rover would buy, in what circumstances the answer would change, and why the honest answer to a boulder field is not a legged robot but a better cost function.

The crater requirement is the central case rather than an afterthought. Opportunity's seven-week struggle to climb out of Eagle Crater in 2004 was not a failure of mobility; it was a rover that entered a crater it could not leave. The book makes that distinction the spine of its argument and gives the perception and planning interfaces that would have prevented it.

The final part is a build: a chassis specification derived from the terrain constraints, an assembly sequence, a wiring scheme with star grounding and a hardwired emergency stop, a software structure, a twelve-stage bring-up procedure, a three-tier bill of materials with current prices and datasheets, and a test protocol that begins with a drawbar pull on a bed of regolith simulant and ends with a parameter sweep over a crater of known geometry.

The mathematics is given in full: the Bekker sinkage and rolling-resistance relations, the drawbar pull balance, the path-cost functional, the cost-of-transport and specific-energy metrics, the elevation and slip models, and the score function that preserves a hard veto. Every concept is explained from first principles, with sidebars for depth and no unexplained jargon.

241 pages, 24 chapters in 6 parts, 9 original figures, 14 tables, 140 index headwords and 178 PDF bookmarks.

Subject headings: Lunar rovers - Navigation and autonomy; Robotic vehicles - Planning and control; Robot vision - Terrain perception; Regolith - Trafficability and wheel interaction; Path planning - Robotics; Moon - Surface exploration; Space robotics - Prototyping.

Keywords
--------

Generic (10): lunar rover; autonomous navigation; robotic exploration; space robotics; robot vision; path planning; terrain perception; obstacle avoidance; rover engineering; prototype construction.

Specific (10): rocker-bogie suspension; regolith trafficability; Bekker parameters; drawbar pull; cost of transport; traversability cost map; vision-based navigation; Field D*; crater avoidance; regolith simulant GRC-1.
