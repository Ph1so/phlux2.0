# Discovered companies

Robotics and robotics-adjacent companies that phlux does not track yet, and the job board each
one uses. Written by `python -m phlux.discovery` (weekly, `.github/workflows/discovery.yml`);
the full data is in [`candidates.json`](candidates.json).

**Last run 2026-12-21:** 398 candidates from yc, seeds · 17 already in `companies.csv` (skipped) · 59 with a job board phlux can read · 24 with internships open now · 3 boards matched by name only · 319 unresolved.

**new** marks companies first seen in this run (25).

## Adding a company

1. Paste its row into `companies.csv`.
2. Add its name to the active list, `lists/robotics.json`. The bot only scrapes companies in that list,
   so a row in `companies.csv` alone is never read.
3. Check `seed_new_companies` in `storage.json`: while it is false, the first scrape treats every
   current posting as new (only internships are emailed).

To check a company by hand: `python -m phlux.discovery detect <careers-or-company-url>`.
To have one checked every run, add a `Name,website` line to [`seeds.txt`](seeds.txt).
Boards with more than 50 postings get `->FILTER:intern` so storage keeps only internships.

## With internships open (24)

| | Company | What they do | Focus | Board | Postings | Internships | Examples |
|---|---|---|---|---|---|---|---|
|  | [Astranis](http://www.astranis.com) | Advanced satellites for high orbits. | adjacent | [greenhouse](https://job-boards.greenhouse.io/astranis) | 142 | 49 | Assembly, Integration, and Test Intern (Summer 2027); Assembly, Integration, and Test Intern (Winter 2027); Automation & Controls Engineeri… |
|  | [REGENT](http://regentcraft.com) | All-electric seagliders for fast, affordable regional transportation | adjacent | [ashby](https://jobs.ashbyhq.com/regent) | 86 | 23 | Aerodynamics Engineering Intern (Summer); Commercial Business Development, Data Intern (Spring Co-Op/Summer); Systems Engineering Intern (C… |
|  | [Astro Mechanica](https://astromecha.co/) | Supersonics for the new Jet Age | adjacent | [ashby](https://jobs.ashbyhq.com/Astro-Mechanica) | 49 | 6 | Test Engineering Intern; Electrical/Avionics Engineering Intern; Propulsion Engineering Intern |
|  | [HyLight](https://www.hylight.aero/) | Unmanned airships for inspecting our critical assets | adjacent | [dover](https://app.dover.com/HyLight/careers/07e7aff2-18e8-4518-8d08-b6a6b165ea97) | 11 | 6 | Airworthiness Engineer - Internship (Stage de fin d'études); Business Development - Internship; Chief of Staff Associate Intern |
|  | [Inversion Space](https://www.inversionspace.com/) | Turning space into a transportation layer for Earth | adjacent | [greenhouse](https://job-boards.greenhouse.io/inversionspace) | 49 | 6 | Avionics Embedded Software Engineer - Summer Internship 2027; Avionics Mechanical Engineer - Summer Internship 2027; Manufacturing Engineer… |
|  | [Spaceium Inc](https://spaceium.com) | In-Space Refueling | robotics | [greenhouse](https://job-boards.greenhouse.io/spaceium) | 11 | 5 | Electrical Intern (Fall 26); Electrical Intern (Summer 27); Electrical Intern (Winter 27) |
|  | [AstroForge](https://www.astroforge.io/) | We Mine Asteroids | robotics | [gem](https://jobs.gem.com/astroforge-io) | 18 | 4 | Asteroid Mining Intern; Integration & Test Engineering Intern; Electrical Engineering Intern |
|  | [AON3D](https://www.aon3d.com) | Additive Manufacturing with advanced materials | robotics | [greenhouse](https://job-boards.greenhouse.io/aon3d) | 6 | 3 | Electrical Engineering Intern; Mechanical Designer Intern; Software Developer Intern |
|  | [Theseus Robotics](https://theseus.bot/) | Humanoids to restock retail shelves & pick orders | robotics | [gem](https://jobs.gem.com/theseus-bot) | 7 | 3 | Robotics Engineering Intern: Navigation & Perception; Robotics Engineering Intern: Teleoperation; Robotics Engineering Intern: Deployment |
|  | [Revise Robotics](https://www.reviserobotics.com/) | Automating refurbishment of $1T in consumer electronics | robotics | [ashby](https://jobs.ashbyhq.com/reviserobotics) | 2 | 2 | Business Development Intern – Summer/Fall 2026; Engineering Intern — Summer/Fall 2026 |
|  | [H3X Technologies](http://h3x.tech/) | The lightest electric aircraft motors in the world. | adjacent | [ashby](https://jobs.ashbyhq.com/h3x-technologies) | 6 | 2 | Electromagnetics Engineering Intern (Spring); Test Engineering Intern (Spring) |
|  | [Helion Energy](http://helionenergy.com) | Building the world's first fusion power plant | adjacent | [ashby](https://jobs.ashbyhq.com/helion) | 57 | 2 | Plasma Diagnostics Summer 2027 Intern; Computational Plasma Research Summer 2027 Intern |
|  | [Odys Aviation](https://www.odysaviation.com/) | Vertical takeoff and landing aircraft for major airlines | adjacent | [ashby](https://jobs.ashbyhq.com/odys-aviation) | 21 | 2 | Robotics & Embedded Systems Intern; Systems Engineering and Integration Intern |
|  | [Human Archive](https://www.humanarchive.ai/) | Infrastructure for Training, Evaluating, and Deploying Physical AI | robotics | [ashby](https://jobs.ashbyhq.com/humanarchive) | 19 | 1 | Founder's Office Intern - Partnerships |
|  | [Innate](https://innate.bot) | Personal AI Robots | robotics | [ashby](https://jobs.ashbyhq.com/innate) | 3 | 1 | Content & Marketing Intern |
|  | [One Robot](https://www.onerobot.io/) | World models for robot evals and training. | robotics | [ashby](https://jobs.ashbyhq.com/onerobot) | 5 | 1 | Machine Learning Intern |
|  | [Overview](https://overview.ai) | Reshaping industrial quality with AI, hardware, and software | robotics | [ashby](https://jobs.ashbyhq.com/overview) | 60 | 1 | Engineering Intern |
|  | [Pivot Robotics](https://pivotrobotics.com) | AI for Robot Arms in Factories | robotics | [ashby](https://jobs.ashbyhq.com/pivotrobotics) | 3 | 1 | Robot Operator Internship (Part-Time) |
|  | [Shinkei Systems](http://www.shinkei.systems) | Robots for longer-lasting, better-tasting fish at scale. | robotics | [kula](https://careers.kula.ai/shinkei) | 16 | 1 | Mechanical Engineering Intern/Associate Engineer |
|  | [Sorting Robotics](https://www.sortingrobotics.com/) | We create automation technology for the cannabis industry. | robotics | [workable](https://apply.workable.com/sorting-robotics/) | 8 | 1 | Robotics Engineering Co-Op Internship |
|  | [Verne Robotics](https://vernerobotics.com/) | AI models that teach robots new skills in hours | robotics | [ashby](https://jobs.ashbyhq.com/Verne) | 8 | 1 | Engineering Intern |
|  | [Apolink](https://apolink.space) | 24/7 satellite connectivity in low Earth orbit | adjacent | [ashby](https://jobs.ashbyhq.com/apolink) | 4 | 1 | Internship General App |
|  | [Orbital Operations](https://www.orbitalops.tech/) | High Thrust Space Vehicles for Satellite Defense | adjacent | [greenhouse](https://job-boards.greenhouse.io/orbitaloperations) | 5 | 1 | Summer 2027 Internship - Engineering |
|  | [Wardstone](https://www.wardstone.us) | The Modular Interceptor Platform | adjacent | [gem](https://jobs.gem.com/wardstone-space) | 13 | 1 | Engineering Intern |

```csv
Astranis,https://job-boards.greenhouse.io/astranis,@greenhouse->FILTER:intern
REGENT,https://jobs.ashbyhq.com/regent,@ashby->FILTER:intern
Astro Mechanica,https://jobs.ashbyhq.com/Astro-Mechanica,@ashby
HyLight,https://app.dover.com/HyLight/careers/07e7aff2-18e8-4518-8d08-b6a6b165ea97,@dover
Inversion Space,https://job-boards.greenhouse.io/inversionspace,@greenhouse
Spaceium,https://job-boards.greenhouse.io/spaceium,@greenhouse
AstroForge,https://jobs.gem.com/astroforge-io,@gem
AON3D,https://job-boards.greenhouse.io/aon3d,@greenhouse
Theseus Robotics,https://jobs.gem.com/theseus-bot,@gem
Revise Robotics,https://jobs.ashbyhq.com/reviserobotics,@ashby
H3X Technologies,https://jobs.ashbyhq.com/h3x-technologies,@ashby
Helion Energy,https://jobs.ashbyhq.com/helion,@ashby->FILTER:intern
Odys Aviation,https://jobs.ashbyhq.com/odys-aviation,@ashby
Human Archive,https://jobs.ashbyhq.com/humanarchive,@ashby
Innate,https://jobs.ashbyhq.com/innate,@ashby
One Robot,https://jobs.ashbyhq.com/onerobot,@ashby
Overview,https://jobs.ashbyhq.com/overview,@ashby->FILTER:intern
Pivot Robotics,https://jobs.ashbyhq.com/pivotrobotics,@ashby
Shinkei Systems,https://careers.kula.ai/shinkei,@kula
Sorting Robotics,https://apply.workable.com/sorting-robotics/,@workable
Verne Robotics,https://jobs.ashbyhq.com/Verne,@ashby
Apolink,https://jobs.ashbyhq.com/apolink,@ashby
Orbital Operations,https://job-boards.greenhouse.io/orbitaloperations,@greenhouse
Wardstone,https://jobs.gem.com/wardstone-space,@gem
```

## With a job board, no internships right now (35)

| | Company | What they do | Focus | Board | Postings |
|---|---|---|---|---|---|
|  | [Nox Metals](https://noxmetals.com) | Supplying America's Industrial Base | robotics | [ashby](https://jobs.ashbyhq.com/nox-metals) | 26 |
|  | [Aerones](http://www.aerones.com) | Robotics for wind turbine maintenance. | robotics | [workable](https://apply.workable.com/aerones/) | 22 |
|  | [Skyways](http://skyways.com) | Creating a new form of air transportation to advance our civilization | robotics | [lever](https://jobs.lever.co/skyways) | 18 |
|  | [Charge Robotics](https://chargerobotics.com/) | Robots that build solar farms | robotics | [ashby](https://jobs.ashbyhq.com/charge-robotics) | 15 |
|  | [CircuitHub](https://circuithub.com) | On-Demand Electronics Manufacturing | robotics | [ashby](https://jobs.ashbyhq.com/circuithub) | 13 |
| **new** | [9 Mothers](https://9mothers.com) | Counter Drone Systems. $1.6m sales. We delivered for the DoW. | robotics | [ashby](https://jobs.ashbyhq.com/9-mothers) | 8 |
|  | [Loombotic](https://www.loombotic.com) | Automating Wire Harness Manufacturing | robotics | [dover](https://app.dover.com/jobs/loombotic) | 8 |
|  | [Neuron Industries](https://neuronindustries.com) | Industrial Controllers built for AI | robotics | [gem](https://jobs.gem.com/neuron) | 8 |
|  | [Andromeda Surgical](http://www.andromedasurgical.com) | Autonomous surgical robots | robotics | [ashby](https://jobs.ashbyhq.com/andromedasurgical) | 6 |
|  | [Trexo Robotics](http://trexorobotics.com) | Exoskeletons to help people walk, starting with children | robotics | [ashby](https://jobs.ashbyhq.com/Trexo%20Robotics) | 5 |
|  | [Volta Labs, Inc.](http://voltalabs.com) | Unlocking the utility of genomics for the world. | robotics | [lever](https://jobs.lever.co/voltalabs) | 5 |
|  | [Atum Works](https://atum.works/) | Gigascale Nanomanufacturing | robotics | [ashby](https://jobs.ashbyhq.com/atumworks) | 3 |
|  | [Fleetzero](https://www.fleetzero.com) | Making all ships robots. | robotics | [lever](https://jobs.lever.co/fleetzero) | 3 |
|  | [Azalea Robotics Corporation](https://azalearobotics.com/) | Automating airport baggage handling with robots. | robotics | [dover](https://app.dover.com/jobs/azalearobotics) | 1 |
|  | [Duranium](https://www.duranium.co/) | Building the next great American light-metals company (Mg + Al) | robotics | [dover](https://app.dover.com/jobs/duranium) | 1 |
|  | [Lucid Bots](https://lucidbots.com/) | Drones that clean and paint up to 8x faster | robotics | [ashby](https://jobs.ashbyhq.com/Lucid-Bots) | 1 |
|  | [Paladin](http://paladindrones.io) | We deploy autonomous drones to 911 calls. Our software gives first… | robotics | [jazzhr](https://paladindrones.applytojob.com/apply) | 1 |
|  | [Tekton Dynamics](https://www.tekton-dynamics.com) | AI control layer for welding robots | robotics | [ashby](https://jobs.ashbyhq.com/tekton-dynamics) | 1 |
|  | [Atomic Industries](http://atomic.industries) | Software orchestrated mass production of plastics | robotics | [ashby](https://jobs.ashbyhq.com/atomicindustries) | 0 |
|  | [Brumby](https://brumby.com) | Robot Cowboys that Herd Cattle with AI Drones | robotics | [ashby](https://jobs.ashbyhq.com/brumby) | 0 |
|  | [Efference](https://efference.ai) |  | robotics | [ashby](https://jobs.ashbyhq.com/efference) | 0 |
|  | [Primordiant](https://primordiant.com) | Autonomous labs run by AI and robot scientists, available as an API. | robotics | [ashby](https://jobs.ashbyhq.com/primordiant) | 0 |
|  | [Vorticity](http://vorticity.xyz/) | The Fastest Scientific Computing Platform on the Planet | robotics | [ashby](https://jobs.ashbyhq.com/vorticity) | 0 |
|  | [Curri](http://www.curri.com) | Moving the world's goods with speed, intelligence, and trust. | adjacent | [ashby](https://jobs.ashbyhq.com/curri) | 33 |
|  | [Hubble Network](https://hubble.com) | Bluetooth to Space | adjacent | [greenhouse](https://job-boards.greenhouse.io/hubblenetwork) | 19 |
|  | [Quindar](https://www.quindar.space) | Infrastructure for Space | adjacent | [ashby](https://jobs.ashbyhq.com/quindar) | 16 |
|  | [Turion Space](https://turionspace.com/) | Moving Things Around in Space, Imaging Space Objects When We're Not | adjacent | [ashby](https://jobs.ashbyhq.com/turion-space) | 14 |
|  | [Albedo](https://albedo.com) | Full-stack VLEO satellite missions | adjacent | [greenhouse](https://job-boards.greenhouse.io/albedo) | 13 |
|  | [Luminate](http://www.luminatemed.com) | We make cancer care at home possible. | adjacent | [bamboohr](https://luminatemedical.bamboohr.com/careers) | 9 |
|  | [Meticulous](https://www.meticulous.ai) | Automated e2e screenshot testing without writing or maintaining tests | adjacent | [ashby](https://jobs.ashbyhq.com/meticulous) | 6 |
|  | [Epsilon3](https://www.epsilon3.io/) | AI-Powered ERP, MES, and Test Software for Complex Operations | adjacent | [lever](https://jobs.lever.co/epsilon3) | 4 |
|  | [Praxis Robotics](https://www.praxisrobotics.io) | Turns real businesses into robotics data vendors | adjacent | [ashby](https://jobs.ashbyhq.com/praxisrobotics) | 4 |
|  | [General Astronautics](https://generalastro.com/) | Superintelligent space Robots | adjacent | [ashby](https://jobs.ashbyhq.com/generalastronautics) | 3 |
|  | [Sorcerer](https://sorcerer.earth) | Building a nervous system for the atmosphere | adjacent | [ashby](https://jobs.ashbyhq.com/sorcerer) | 1 |
|  | [Seabound](http://seabound.co) | Carbon capture equipment for ships | adjacent | [dover](https://app.dover.com/jobs/seabound) | 0 |

```csv
Nox Metals,https://jobs.ashbyhq.com/nox-metals,@ashby
Aerones,https://apply.workable.com/aerones/,@workable
Skyways,https://jobs.lever.co/skyways,@lever
Charge Robotics,https://jobs.ashbyhq.com/charge-robotics,@ashby
CircuitHub,https://jobs.ashbyhq.com/circuithub,@ashby
9 Mothers,https://jobs.ashbyhq.com/9-mothers,@ashby
Loombotic,https://app.dover.com/jobs/loombotic,@dover
Neuron Industries,https://jobs.gem.com/neuron,@gem
Andromeda Surgical,https://jobs.ashbyhq.com/andromedasurgical,@ashby
Trexo Robotics,https://jobs.ashbyhq.com/Trexo%20Robotics,@ashby
Volta Labs,https://jobs.lever.co/voltalabs,@lever
Atum Works,https://jobs.ashbyhq.com/atumworks,@ashby
Fleetzero,https://jobs.lever.co/fleetzero,@lever
Azalea Robotics Corporation,https://app.dover.com/jobs/azalearobotics,@dover
Duranium,https://app.dover.com/jobs/duranium,@dover
Lucid Bots,https://jobs.ashbyhq.com/Lucid-Bots,@ashby
Paladin,https://paladindrones.applytojob.com/apply,@jazzhr
Tekton Dynamics,https://jobs.ashbyhq.com/tekton-dynamics,@ashby
Atomic Industries,https://jobs.ashbyhq.com/atomicindustries,@ashby
Brumby,https://jobs.ashbyhq.com/brumby,@ashby
Efference,https://jobs.ashbyhq.com/efference,@ashby
Primordiant,https://jobs.ashbyhq.com/primordiant,@ashby
Vorticity,https://jobs.ashbyhq.com/vorticity,@ashby
Curri,https://jobs.ashbyhq.com/curri,@ashby
Hubble Network,https://job-boards.greenhouse.io/hubblenetwork,@greenhouse
Quindar,https://jobs.ashbyhq.com/quindar,@ashby
Turion Space,https://jobs.ashbyhq.com/turion-space,@ashby
Albedo,https://job-boards.greenhouse.io/albedo,@greenhouse
Luminate,https://luminatemedical.bamboohr.com/careers,@bamboohr
Meticulous,https://jobs.ashbyhq.com/meticulous,@ashby
Epsilon3,https://jobs.lever.co/epsilon3,@lever
Praxis Robotics,https://jobs.ashbyhq.com/praxisrobotics,@ashby
General Astronautics,https://jobs.ashbyhq.com/generalastronautics,@ashby
Sorcerer,https://jobs.ashbyhq.com/sorcerer,@ashby
Seabound,https://app.dover.com/jobs/seabound,@dover
```

## Matched by name only — check before adding (3)

A board under the company's name exists, but nothing on it names the company's site,
so it may belong to a same-name company. Open the board before pasting its row.

| | Company | What they do | Focus | Board | Postings | Internships | Examples |
|---|---|---|---|---|---|---|---|
|  | [Preload](https://preload.ai) | The physical intelligence layer for surgery | robotics | [greenhouse](https://job-boards.greenhouse.io/preload) | 3 | 0 |  |
|  | [Heart Aerospace](http://www.heartaerospace.com) | Heart makes electric airplanes with an all-electric range of 250 miles | adjacent | [greenhouse](https://job-boards.greenhouse.io/heartaerospace) | 0 | 0 |  |
|  | [Remora](https://www.remoracarbon.com) | Modular carbon capture | adjacent | [greenhouse](https://job-boards.greenhouse.io/remoracarbon) | 7 | 0 |  |

```csv
Preload,https://job-boards.greenhouse.io/preload,@greenhouse
Heart Aerospace,https://job-boards.greenhouse.io/heartaerospace,@greenhouse
Remora,https://job-boards.greenhouse.io/remoracarbon,@greenhouse
```

## Unresolved (319)

No board phlux can read was found. Some have none (small teams hiring by email);
others use a job system phlux has no reader for, or block scripted visits.
96 say on YC that they are hiring; their YC jobs pages are linked.

| | Company | What they do | Focus | Why |
|---|---|---|---|---|
|  | [6thSense](https://6thsense.dev) | Nervous System for Physical AI | robotics | no board linked from its site (8 pages) or found under its name |
|  | [Advanced Metal Research](https://advancedmetalresearch.com/) | Machine intelligence for American Welding | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Agency Tool Company](https://agencytool.com) | Reliable infrastructure to build, deploy and manage real-world robots. | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Aktoria Robotics](https://aktoria.com/) | Human as API for robots | robotics | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/aktoria-robotics/jobs) |
|  | [Albacore Inc.](https://www.albacore.inc) | Drone submarines | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Alchemy](http://www.alchemynano.com) | Nanotechnology-enabled coatings for automotive and defence sectors | robotics | no board linked from its site (7 pages) or found under its name |
|  | [AlgoSurg Inc](http://www.algosurg.ai) | Surgical AI for medical device companies: Patient scan to robot-ready… | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Allus AI](https://allus.ai) | Transforming manufacturing with our next-gen Vision Foundation Model | robotics | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/allus-ai/jobs) |
|  | [Almond](https://almond.bot/) | America's robot factory | robotics | uses YC Work at a Startup, which phlux has no reader for · hiring on [YC](https://www.ycombinator.com/companies/almond-2/jobs) |
|  | [Antropi Robotics](https://www.antropi.world/) | Autonomous factories that turn designs into metal parts, in days | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Applied Kinetics](https://appliedkinetics.ai) | AI-native manufacturing for data centers | robotics | no board linked from its site (7 pages) or found under its name |
|  | [ArchForm](http://archform.com) | Replacing orthodontic braces with our clear aligner and software | robotics | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/archform/jobs) |
|  | [Archgen Labs](https://www.archgenlabs.com) | AI native chip design to stack transistors in 3D to build 40% faster… | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Aseon Labs](https://aseon.com/) | Robotic pitstops for self-driving cars | robotics | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/aseon-labs/jobs) |
|  | [Asim](https://www.asim-group.com) | Enable robots to operate safely in the real world. | robotics | site blocked: Vercel bot wall on https://www.asim-group.com/ |
|  | [Asimov](https://tryasimov.ai/) | Real-world human movement data for humanoid robots | robotics | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/asimov/jobs) |
|  | [autarc](https://www.autarc.energy/global) | autarc is the agentic OS for energy installers. | robotics | uses Personio, which phlux has no reader for |
|  | [AutoPallet Robotics](https://autopallet.bot) | We make robots that move boxes in warehouses | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Autumn Labs](https://www.autumnlabs.io/) | Datadog for industrial robots | robotics | no board linked from its site (8 pages) or found under its name |
|  | [Aviern](https://aviern.com/) | Unmanned cargo airplanes | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Avion](http://www.avion.health) | Avion builds and operates autonomous eVTOL drones that deliver vital… | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Axal](https://www.axal.ai/) | We assemble PCBs in under 48 hours for quantities under 10 | robotics | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/axal/jobs) |
|  | [Axial](https://axialcompute.com) | Accelerated Physics Kernels for Computational Engineering | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Axonnic](https://www.axonnic.com) | Capturing Human Skill | robotics | no board linked from its site (7 pages) or found under its name |
|  | [b12 Labs](https://b12-labs.com/) | Making hard molecules for Pharma and Biotech | robotics | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/b12-labs/jobs) |
| **new** | [Bayworks](https://bayworks.app) | Intelligence that keeps America’s vehicles running | robotics | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/bayworks/jobs) |
|  | [Beanstalk](http://beanstalk.farm) | Great tasting produce, farmed around the corner | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Bite Ninja](http://www.biteninja.com) | Remote labor for restaurants | robotics | uses YC Work at a Startup, which phlux has no reader for |
|  | [BotBuilt](https://www.botbuilt.com) | We use robots to build houses. | robotics | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/botbuilt/jobs) |
|  | [Bramante](https://www.bramantebio.com) | Life sciences reagents and software | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Bucket Robotics](https://bucket.bot) | Defect detection for manufacturing built from CAD and synthetic data. | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Buoyant Aero](https://www.buoyant.aero) | Bringing back blimps | robotics | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/buoyant-aero/jobs) |
| **new** | [Caladh](https://caladh.com) | Anti-drone defense for the maritime domain | robotics | no board linked from its site (7 pages) or found under its name |
|  | [ChemPilot.ai](https://chempilot.ai/) | Discover novel defense related materials/molecules. | robotics | no board linked from its site (7 pages) or found under its name |
|  | [chrt](https://chrt.com) | chrt is a logistics platform for time-critical shipping | robotics | no board linked from its site (8 pages) or found under its name |
|  | [Colony](https://colony.tech) | Long-range drone network for world data collection | robotics | no board linked from its site (8 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/colony/jobs) |
|  | [Cortex AI](https://cortexrobot.ai/) | Large-scale real-world robot & human data for embodied AI | robotics | no board linked from its site (8 pages) or found under its name |
|  | [Darwin Robotics](https://darwinrobotics.ai) | Robot technicians for AI infrastructure | robotics | uses YC Work at a Startup, which phlux has no reader for · hiring on [YC](https://www.ycombinator.com/companies/darwin-robotics/jobs) |
|  | [Datoric](https://www.datoric.com) | The training data R&D engine for physical AI | robotics | no board linked from its site (8 pages) or found under its name |
|  | [Dawn Industries](https://www.dawnxr.com) | Making Robots Easy to Deploy in Factories Today | robotics | no board linked from its site (7 pages) or found under its name |
|  | [DeepAware AI (Robotics Center of Silicon Valley)](https://roboticscenter.ai/) | Robots, parts & RL envs & evals - delivered in 48 hrs / pickup in SF. | robotics | no board linked from its site (8 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/deepaware-ai-robotics-center-of-silicon-valley/jobs) |
|  | [DeepReach Inc.](http://www.deepreach.ai) | Network for Physical AI Data Business | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Degla Inc](https://degla.ai) | Your intent. Onboard autonomous execution. | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Deploy Robotics](https://deployrobotics.co/) | Deploying AI powered robots to automate complex tasks | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Double Robotics](https://doublerobotics.com) | Telepresence robots | robotics | site unreachable: https://doublerobotics.com/ unreachable (ConnectionError) |
|  | [Dreamscale Labs](https://dreamscalelabs.com) | Cloud inference for robotics | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Earendil Robotics](https://earendil.io) | Drone swarm defence at a small-unit level | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Eden Robotics](https://www.edenrobotics.ai) | Autonomous services for humanity. | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Edgerun](https://edgerun.com) | Military exoskeletons | robotics | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/edgerun/jobs) |
|  | [Elodin](https://elodin.systems/) | Unified flight software and hardware for the mission of tomorrow | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Ember Robotics](https://www.emberrobotics.com) | Datadog for robots | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Enact](https://enact.company) | Real-world RL environments for robotics models | robotics | no board linked from its site (7 pages) or found under its name |
| **new** | [Enjamb Labs](https://www.enjamb.ai) | Earned Intelligence. Data, RL environments and custom models | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Fern](https://fern.bot) | RL environments for robotics companies | robotics | no board linked from its site (7 pages) or found under its name |
|  | Flirtey (SkyDrop) | Flirtey is the world’s first commercial drone delivery service | robotics | no website, and no board found under its name |
|  | [Flux Auto](https://fluxauto.ai) | Physical AI for Warehouses and Factories | robotics | no board linked from its site (8 pages) or found under its name |
|  | [Flywheel AI](https://useflywheel.ai/) | Waymo for excavators | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Forerunner](https://tryforerunner.com) | Quick-turn bent tube shop for aerospace, energy, industrials | robotics | site blocked: Vercel bot wall on https://tryforerunner.com/ |
| **new** | [Foreshadow Industries](https://foreshadow-industries.ai/) | Defense robotics built on AI models that reason over space and time | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Forge Automation](https://www.forgeautomation.ca) | Software Enabled CNC Parts Supplier | robotics | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/forge-automation/jobs) |
|  | [Forge Robotics](https://forge-robotics.com) | A robotics intelligence system for metal fabrication | robotics | no board linked from its site (8 pages) or found under its name |
|  | [Four Growers](https://fourgrowers.com/) | Robots that feed the world - robotic harvesting and analytics | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Genecis Bio](https://www.genecis.co/) | Makes guilt-free plastics from food waste | robotics | no board linked from its site (7 pages) or found under its name |
|  | [General Aviation Company](https://generalaviation.com) (tracked *General Motors* is a similar name) | Fixing air traffic control with remote towers | robotics | no board linked from its site (7 pages) or found under its name |
|  | [General Instinct](https://general-instinct.com/) | Deployment infrastructure for Physical AI | robotics | no board linked from its site (7 pages) or found under its name |
|  | [General Trajectory](https://www.generaltrajectory.com/) | AI for the physical world | robotics | no board linked from its site (7 pages) or found under its name |
|  | [GreaseBoss](https://www.greaseboss.com.au) | GreaseBoss verifes industrial machinery is greased correctly | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Greypoint Industries](https://greypointindustries.com/) | Building drone swarms that hunt hidden enemies. | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Grip](https://www.griprobotics.ai) | Robots for waste manipulation | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Guardian RF](https://guardianrf.com/) | Drone detection for US defense and national security | robotics | uses YC Work at a Startup, which phlux has no reader for · hiring on [YC](https://www.ycombinator.com/companies/guardian-rf/jobs) |
|  | [HABIT Labs](https://habit.inc) | Accelerating world models. | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Hebbian Robotics](https://hebbianrobotics.com/) | Foundational infrastructure for Physical AI | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Hedgehog](http://hedgehogfoods.com) | Building robotic mushroom farms | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Hemlock](https://hemlock.inc) | Force data collected at scale for training physical AI models | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Hermes Robotics](http://hermes-robotics.com) | Autonomous street sweeping as a service by retro-fitting vehicles | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Hilstart](https://hilstart.io/) | Autonomous Hardware Testing | robotics | no board linked from its site (7 pages) or found under its name |
| **new** | [HIRO Industries](https://hiroindustries.com) | We’re building an American robotics platform, starting with Origin,… | robotics | no board linked from its site (7 pages) or found under its name |
|  | [horizontal.](https://horizontal-tech.com) | AI agents that run autonomous factory operations end-to-end. | robotics | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/horizontal/jobs) |
|  | [Hub Labs](https://hub.xyz) | Deployment and data infrastructure for Embodied AI. | robotics | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/hub-labs/jobs) |
|  | [Hundred](http://hundred.systems/) | Replacing human visual inspection for precision hardware parts | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Illuminant Surgical](https://www.illuminant.ai/) | A new way of seeing inside the human body. | robotics | uses YC Work at a Startup, which phlux has no reader for |
|  | [IMPACT Drones](https://www.impact-drones.com) | Air Defense as a Service for Civilian Infrastructure. | robotics | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/impact-drones/jobs) |
|  | [Impossible Metals](https://impossiblemetals.com) | Underwater robotic vehicles that collect battery metals responsibly | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Industrial Next](https://www.industrialnext.ai) | IndustrialNext builds the AI brain for manufacturing –… | robotics | no board linked from its site (7 pages) or found under its name |
|  | [InLoop Robotics](https://inloop-robotics.com/) | Robotic arms that pick and pack your orders. | robotics | uses YC Work at a Startup, which phlux has no reader for |
|  | [Intelligence Factory](https://intelligence-factory.com) | Human Intelligence for Robots | robotics | uses YC Work at a Startup, which phlux has no reader for · hiring on [YC](https://www.ycombinator.com/companies/intelligence-factory/jobs) |
|  | [Intelline](https://www.intelline.ca/) | Intelline makes the world's most efficient fuel agnostic engines for… | robotics | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/intelline/jobs) |
|  | [Inversion Semiconductor](https://www.inversionsemi.com) | Manufacturing the most powerful chips, 15x faster | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Iron Grid](https://getirongrid.com/) | AI-Native Data Center Engineering | robotics | site blocked: Cloudflare bot wall on https://www.getirongrid.com/jobs |
|  | [Isengard Industries Inc](http://isengardindustries.com/) | Mass-produced AI strike systems and Counter-UAS | robotics | uses YC Work at a Startup, which phlux has no reader for |
|  | [JetPack Aviation](http://www.jetpackaviation.com) | Flying motorcycles | robotics | site unreachable: http://www.jetpackaviation.com/ unreachable (SSLError) |
|  | [Kairox Systems](http://www.kairoxsys.com/) | Autonomous drones that fly and swim | robotics | no board linked from its site (8 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/kairox-systems/jobs) |
|  | [Kalam Labs](http://www.kalamlabs.in) | Autonomous Stratospheric UAVs | robotics | site unreachable: http://www.kalamlabs.in/ answered 402 · hiring on [YC](https://www.ycombinator.com/companies/kalam-labs/jobs) |
|  | [Libra Robotics](https://www.librabots.com/) | Robot Deployment Engine | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Lightberry](https://lightberry.com) | Robots with soul | robotics | no board linked from its site (8 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/lightberry/jobs) |
|  | [Linewise](https://linewise.io/) | Industrial data layer for physical RSI | robotics | no board linked from its site (8 pages) or found under its name |
|  | [Lux Foods](https://www.luxfoods.xyz) | Crops engineered for premium fruit, grown without sunlight. | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Manifold](https://www.manifoldindustries.ai/) | Drop-in robotic labor that works on Day 1 | robotics | no board linked from its site (7 pages) or found under its name |
| **new** | [Mantle Machines](https://www.mantlemachines.com/) | The pit crew for machines and robots. | robotics | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/mantle-machines/jobs) |
|  | [Mars Auto](https://marsauto.com) | Autonomous trucks to fully automate long-haul freight shipping | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Mass Magnetics](https://massmagnetics.com/) | USA-made magnetics for robotics and defense. | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Mbodi AI](https://www.mbodi.ai/) | Industrial Robots that Learn and Operate Like Humans | robotics | uses YC Work at a Startup, which phlux has no reader for · hiring on [YC](https://www.ycombinator.com/companies/mbodi-ai/jobs) |
|  | [Meter Feeder](http://www.meterfeeder.com) | Helping fleets find and pay parking tickets | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Micora](https://micora.com) | Terrestrial scale energy developer | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Milliray](https://milliray.com/) | Technology to detect and track small drones | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Miru](https://www.mirurobotics.com) | Config Management for Robotics | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Mobius Materials](https://www.mobiusmaterials.com) | The spot market for semiconductors | robotics | no board linked from its site (8 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/mobius-materials/jobs) |
|  | [Morphle Labs](https://morphlelabs.com) | Robotic Automation for cancer diagnostics - Robotic Microscopes &… | robotics | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/morphle-labs/jobs) |
|  | [MorphoAI](https://morpho.ai/) | Hardware foundation models to invent new mechanical products | robotics | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/morphoai/jobs) |
|  | [Most Robotic](https://mostrobotic.com/) | Robotics research lab | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Moving Atoms](https://movingatoms.ai/) | AI Scan to BIM | robotics | no board linked from its site (8 pages) or found under its name |
|  | [Nebullam (DBA Clayton Farms)](http://ClaytonFarms.com) | We put farms inside restaurants, so customers get healthier food and… | robotics | site blocked: Cloudflare bot wall on http://claytonfarms.com/ |
|  | [Neuromorphic](https://www.neuromorphic.vision/) | Building robots to automate wetlabs | robotics | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/neuromorphic/jobs) |
|  | [Nextera Robotics \| DIDGE.ai](https://nexterarobotics.com) | AI-native Robotics | robotics | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/nextera-robotics-didgeai/jobs) |
|  | [Nine Fives](https://ninefives.com/) | RF test equipment for next-gen spacecraft, drones, and cellphones | robotics | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/nine-fives/jobs) |
| **new** | [Nines](https://ninesrobotics.ai/) | Robot pit crew for AI data centers | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Nori](http://norirobotics.com) | The most capable American-made humanoid robot for $1,688 | robotics | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/noril1/jobs) |
|  | [Null Labs](https://n0labs.com) | End-to-end Simulation for Defense Autonomy | robotics | no board linked from its site (7 pages) or found under its name |
| **new** | [Nutation Research](https://www.nutationresearch.com/) | Embodied super-intelligence that learns and behaves like humans | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Nuum Robotics](https://nuumrobotics.com/) | Snake-like robots for maintenance inside machinery. | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Observant AI](https://www.observantai.com) | iPhone-based driver monitoring for commercial fleets. | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Odin Robotics](https://odin-robotics.com) | Automating existing factories with robots that reprogram themselves. | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Open Actuation](https://openactuation.com) | Purpose-built, quick-turn robot actuators and drone motors | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Opentrons](http://opentrons.com) | We make robots for biologists. | robotics | uses Jobvite, which phlux has no reader for |
|  | [OpenVector](https://openvector.com) | AI that turns any camera to an autonomous worker with real-time vision | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Orangewood Labs](http://www.orangewood.co) | Orangewood builds amazing robots that people want. | robotics | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/orangewood-labs/jobs) |
|  | [Ornadyne](https://ornadyne.com/) | We're building robot birds for surveillance. | robotics | no board linked from its site (7 pages) or found under its name |
|  | [OS3](https://os3robotics.com/) | Affordable, intelligent humanoid robots built to deploy at scale | robotics | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/os3/jobs) |
| **new** | [Outworld Labs](https://outworldlabs.com) | Robotics simulation indistinguishable from reality | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Pacific](https://pacificmachines.com) | Robotic factories to mass produce data centers | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Parametric](https://parametric.company/) | Physical businesses that run themselves | robotics | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/parametric/jobs) |
|  | [Pave Robotics](https://pave-robotics.com) | Robots that repair roads | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Perceptive Technologies](https://www.perceptive.io) | Automated tooth cutting for dentists using imaging, AI and robotics | robotics | no board linked from its site (7 pages) or found under its name |
|  | [PerfectBit, Inc.](https://perfectbit.ai) | Robotics | robotics | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/perfectbit-inc/jobs) |
|  | [Persist AI](http://www.persist-ai.com) | Developing long-lasting drug formulations 50% faster | robotics | no board linked from its site (7 pages) or found under its name |
| **new** | [Phase Robotics](https://phaserobotics.cc) | Small precision actuators for robot hands | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Phases](https://phases.ai) | AI for the physical world | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Philon](https://philon.ai/) | General Purpose Robots | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Physical Turing](https://physicalturing.ai/) | Next generation robot deployer | robotics | no board linked from its site (8 pages) or found under its name |
|  | [Pide Directo](http://pidedirecto.mx) | One-stop-shop for restaurants to operate and grow their business. | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Piggy Robotics](https://piggyrobotics.com) | Humanoid robots that do your chores for the price of an iPhone! | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Polymath Robotics](http://www.polymathrobotics.com) | General Autonomy for Industrial Vehicles | robotics | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/polymath-robotics/jobs) |
|  | [Pop Meals](https://popmeals.com) | Pop Meals is a restaurant chain without chefs. All recipes are… | robotics | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/pop-meals/jobs) |
|  | [Proception Inc](https://proception.ai/) | Making humanoids dexterous enough to thread a needle | robotics | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/proception-inc/jobs) |
|  | [Proprio Robotics](https://www.propriorobotics.com/) | Robots to maintain and assemble data centers | robotics | no board linked from its site (7 pages) or found under its name |
|  | [ProvenMetal](https://provenmetal.com) | AI-native electronics manufacturing for the American industrial base | robotics | uses YC Work at a Startup, which phlux has no reader for · hiring on [YC](https://www.ycombinator.com/companies/provenmetal/jobs) |
| **new** | [Prox](https://useprox.com) | Robotics deployment for critical industries. | robotics | no board linked from its site (8 pages) or found under its name |
|  | [Radical](https://www.radicalaero.com/) | Building persistent, high-performance infrastructure in the sky | robotics | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/radical/jobs) |
|  | [Relari](https://www.relari.ai/) | Building dexterous robots that learn from human biomechanics | robotics | uses YC Work at a Startup, which phlux has no reader for · hiring on [YC](https://www.ycombinator.com/companies/relari/jobs) |
|  | [Remy AI](https://www.tryremy.ai/) | Automating dexterous tasks in warehouses with AI-powered robots | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Reshape Biotech](http://reshapebiotech.com/) | Robots that automate the everyday tasks of microbiologists. | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Revolve Surgical](https://revolvesurgical.com/) | Surgical robotics for every operating room | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Rhem Labs](https://rhem.ai) | Robots that care for humans | robotics | no board linked from its site (8 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/rhem-labs/jobs) |
|  | [RMFG](https://www.rmfg.com) | Advanced Contract MFG for fast moving hardware companies | robotics | no board linked from its site (8 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/rmfg/jobs) |
|  | [Robocurve](https://robocurve.org) | Evals for robots | robotics | no board linked from its site (8 pages) or found under its name |
|  | [Rodeo Robotics](https://www.rodeorobotics.com/) | Robots for vehicle maintenance. | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Rownd](https://rownd.ai) | Fully autonomous defense solutions for the global edge. | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Runtime](https://runtime.si/) | Agentic Robotics | robotics | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/runtime-si/jobs) |
|  | [Salem Robotics Inc](https://salemroboticsinc.com) | Deploying robots to replace workers in hazardous spaces | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Saphira AI](https://saphira.ai) | The Enablement Layer for Physical AI | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Seaflight Technologies](https://www.seaflight.tech) | We make the world's most efficient aircraft | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Seeing Systems](https://www.seeing-systems.com) | Modular AI-Commanded Drones for Defence | robotics | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/seeing-systems/jobs) |
|  | [Sensei](https://senseirobotics.com) | Robotic Training Data at Scale | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Servo7](https://servo7.com) | Container unloading robots for warehouses | robotics | no board linked from its site (8 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/servo7/jobs) |
|  | [Shepherd Robotics](https://shepherdrobotics.ai/) | Robots for high skilled labor powering AI infrastructure | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Shiraz AI](https://shiraz.ai) | Robots that learn on the job | robotics | no board linked from its site (8 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/shiraz-ai/jobs) |
|  | [shotwell.ai](http://shotwell.ai/) | Annotations for robotics data | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Silica](https://silicamachines.com/) | Actuators for Physical AI | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Sinovia Technologies](http://www.sinoviatech.com) | Flexible printed OLED displays. | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Sinter](https://sinter.systems) | Accelerated plastics manufacturing | robotics | no board linked from its site (7 pages) or found under its name |
|  | [SOMATIC](http://getsomatic.com) | Bathroom cleaning robots for office buildings. | robotics | no board linked from its site (7 pages) or found under its name |
| **new** | [SPITA Labs](https://www.spitalabs.com) | Networking for power and data in robots and servers | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Splash Inc.](https://splash9.com/) | Autonomous patrol-boats for National Security | robotics | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/splash-inc/jobs) |
|  | SRTX | Powering a better future for textiles. | robotics | no website, and no board found under its name |
|  | [StableBrowse](https://stablebrowse.ai/) | Building the Data Infrastructure layer for Physical AI. | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Streamline Systems](https://streamlinesystems.ltd/) | Building the replacement for GPS | robotics | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/streamline-systems/jobs) |
|  | [StrideQ](https://strideq.com) | Automated phone ordering system for restaurants | robotics | site unreachable: https://strideq.com/ answered 507 |
|  | [Super Powers Mobility (SPM)](https://www.spm.us) | Defense compliant modular battery packs and power systems | robotics | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/super-powers-mobility-spm/jobs) |
|  | [Switchboard](https://www.onswitchboard.com) | Technology for Trucking | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Synapse Semiconductor](https://synapsesemi.org) | New semiconductors that merge compute and vision | robotics | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/synapse-semiconductor/jobs) |
|  | [Synphony](https://www.synphony.co/) | Train and deploy robots for any task in any embodiment, quickly. | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Taobotics](http://www.taobotics.com) | Autonomous robots for retails. | robotics | no board linked from its site (7 pages) or found under its name |
|  | [teaBOT](http://teaBOT.com) | A robot that makes tea! | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Tenet Industries](https://www.tenetindustries.com) | Most customer-friendly PCB Assembly & EMS company | robotics | no board linked from its site (8 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/tenet-industries/jobs) |
|  | [Tensr](https://tensr.com/) | Robotic factories that build robots | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Terraferma](https://terraferma.ai) | We make proteins. | robotics | no board linked from its site (7 pages) or found under its name |
|  | [The Robot Learning Company](https://www.robot-learning.co/) | Tools for the next era of physical automation. | robotics | no board linked from its site (7 pages) or found under its name |
|  | [ThereCraft](https://therecraft.com) |  | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Theseus](https://theseus.us) | GPS Denied Navigation for Drones | robotics | uses YC Work at a Startup, which phlux has no reader for · hiring on [YC](https://www.ycombinator.com/companies/theseus/jobs) |
|  | [Topological](https://www.topological.com) | Physics-based foundation models for CAD optimization. | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Tornyol](https://tornyol.com/) | We build micro-drones that kill mosquitoes. | robotics | no board linked from its site (7 pages) or found under its name |
|  | [twentyfour26](https://twentyfour26.com/) | Autonomous factories in America making machined parts under 24 hours. | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Twolabs](https://twolabs.ai) | RL environments for physical engineering work. | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Ultrasonium](https://ultrasonium.com/) | Metal manufacturing, faster, cheaper, and more versatile. | robotics | no board linked from its site (8 pages) or found under its name |
|  | [UXDuck](https://uxduck.com) | Build better drones. Run better missions. | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Velontra](https://www.velontra.com/) | Hypersonic space plane that can take-off from any location and weather | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Vendra](https://vendra.io/) | Custom Parts, Manufactured in America 🇺🇸 | robotics | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/vendra/jobs) |
|  | [Vernius Systems, Inc.](https://www.vernius.systems) | Mass-deployable radars for air defense | robotics | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/vernius-systems-inc/jobs) |
| **new** | [Vibe Robotics](https://viberobotics.co) | Robotics workforce for hotels | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Voltair](https://voltairlabs.com/) | Autonomous Drones for Earth Observation | robotics | uses YC Work at a Startup, which phlux has no reader for · hiring on [YC](https://www.ycombinator.com/companies/voltair/jobs) |
|  | [Waddle Labs](https://www.waddlelabs.ai/) | LLMs that control robots | robotics | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/waddle-labs/jobs) |
|  | [Well Principled](https://wellprincipled.com) | The neural engine for autonomous robots | robotics | no board linked from its site (7 pages) or found under its name |
| **new** | [Wye Power](https://wyepower.co) | AI-Enabled Power Equipment Manufacturer | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Yondu](https://yondu.ai/) | General Purpose Robotics for Logistics Automation | robotics | uses YC Work at a Startup, which phlux has no reader for · hiring on [YC](https://www.ycombinator.com/companies/yondu/jobs) |
|  | [Yoshi Mobility](https://www.yoshimobility.com) | Making car ownership and management frictionless. | robotics | no board linked from its site (7 pages) or found under its name |
|  | [Yummy Future](https://yummy-future.com) | We build robotic workforces for the food & beverage industry. | robotics | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/yummy-future/jobs) |
|  | [Zeitview](https://www.zeitview.com/) | Inspection software for renewable energy & sustainable infrastructure | robotics | uses Trakstar Hire, which phlux has no reader for |
|  | [Zeon Systems](https://www.zeonsystems.ai/) | AI-powered robotics for scientific lab automation. | robotics | no board linked from its site (7 pages) or found under its name |
|  | [ZETA SURGICAL](http://zetasurgical.com) | Next-Generation Surgical Navigation and Robotics | robotics | no board linked from its site (7 pages) or found under its name |
|  | [1849 bio](https://www.1849.bio) | Engineering microbes for miners to unlock billions in trapped metal | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [83 Sciences](https://83sciences.ai) | AI-native materials discovery powered by unpublished experimental data | adjacent | uses YC Work at a Startup, which phlux has no reader for · hiring on [YC](https://www.ycombinator.com/companies/83-sciences/jobs) |
|  | [Advano](http://www.advano.io) | Advano is a battery technology company that improve the longevity of… | adjacent | site unreachable: http://www.advano.io/ unreachable (ConnectionError) |
|  | [Aerogen Systems](https://www.aerogensystems.com/) | Modernizing Chip Manufacturing Infrastructure | adjacent | no board linked from its site (7 pages) or found under its name |
| **new** | [Ailit](https://ailitrail.com/) | Electrifying North American freight rail with swappable batteries. | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [Airhart Aeronautics](https://www.airhartaero.com/) | Airplanes anyone can fly | adjacent | uses YC Work at a Startup, which phlux has no reader for · hiring on [YC](https://www.ycombinator.com/companies/airhart-aeronautics/jobs) |
|  | [AirMyne](http://www.airmyne.com) | Building systems to remove carbon dioxide from air at industrial scale | adjacent | site unreachable: http://www.airmyne.com/ unreachable (ConnectionError) |
|  | [Airthium](http://www.airthium.com) | Decarbonized heat and power cheaper than fossil fuels | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [Alba Orbital](https://www.albaorbital.com) | We make satellites to image everywhere on Earth, every 15 minutes | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [AmpUp](https://ampup.io) | We make EV charging as simple and reliable as LED lights | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [Andson Biotech](http://www.andsonbiotech.com) | Empowering Mass Spec for Biotech and Beyond | adjacent | site unreachable: http://www.andsonbiotech.com/ unreachable (ConnectionError) |
| **new** | [antimattr](https://www.antimattr.one/project-mnemosyne) | voice-first hardware interface for human-agent interaction | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [Applied Electrodynamics, Inc.](https://www.ae-dyn.com/) | A new kind of camera that can see through walls. | adjacent | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/applied-electrodynamics-inc/jobs) |
|  | [Ares Industries](https://aresindustries.com) | Building low-cost cruise missiles | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [Arlo Industries](https://arlo1.com/) | Track drones and missiles without radars - Accurate, Passive, Scalable | adjacent | uses YC Work at a Startup, which phlux has no reader for |
|  | [Array Labs](https://www.arraylabs.io/) | We're building satellites to create a real-time 3D map of the world. | adjacent | lever 'arraylabs' could not be read: 404 Client Error: Not Found for url: https://api.lever.co/v0/postings/arraylabs?mode=json · hiring on [YC](https://www.ycombinator.com/companies/array-labs/jobs) |
|  | [Atomarine](https://atomarine.co) | Floating nuclear powered data centers at sea. | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [Auricle](https://auricle.com) | Neurostimulation implant to restore hearing & speech understanding | adjacent | no board linked from its site (7 pages) or found under its name |
| **new** | [Avout](https://www.avoutcapital.com) | Financing the physical buildout of the American frontier | adjacent | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/avout/jobs) |
|  | [AxionOrbital Space](https://axionorbital.space/) | Foundation models for 24/7 Earth Observation | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [Basalt](https://basalt.space/) | Constellations as a Service | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [Baud](https://baudlabs.ai) | AI chips purpose-built for world models and media generation | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [Beyond Aero](https://www.beyond-aero.com/) | First electric business aircraft designed for hydrogen propulsion | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [Biocartesian](https://www.biocartesian.com) | Converting biology into digital molecular maps | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [Boom](https://boomsupersonic.com/) | Supersonic passenger airliners and supersonic power turbines | adjacent | site blocked: Cloudflare bot wall on https://boomsupersonic.com/go/jobs/dd8a32fb-b2d4-4052-a8e4-6aaab31af70c?from=home |
|  | [Cactus Compute](https://www.cactuscompute.com/) | Automation Foundation Models For Tiny Devices | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [Care Weather](https://www.careweather.com) | The highest-accuracy global weather data from low-cost flat satellites | adjacent | rippling 'careweather' could not be read: 403 Client Error: Forbidden for url: https://ats.rippling.com/api/v2/board/careweather/jobs?page=0&pageSize=100 |
|  | [Cascade Space](https://cascadespace.com) | Commercial alternative to the Deep Space Network | adjacent | no board linked from its site (8 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/cascade-space/jobs) |
| **new** | [Central Blue](https://www.centralblue.ai/) | The power grid for space: we build power-beaming satellites. | adjacent | site blocked: Cloudflare bot wall on https://www.centralblue.ai/careers |
|  | [Conductor Quantum](https://www.conductorquantum.com) | AI that operates quantum computers for scientific discovery | adjacent | uses YC Work at a Startup, which phlux has no reader for · hiring on [YC](https://www.ycombinator.com/companies/conductor-quantum/jobs) |
|  | [Consus](https://www.consus.io) | The fastest and cheapest way to use AI with ITAR or CUI data. | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [Coulomb AI](https://coulomb.ai/) | Battery Observability Platform for Electric Vehicles | adjacent | no board linked from its site (8 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/coulomb-ai/jobs) |
|  | [Daqstra](https://www.daqstra.com) | AI-native test infrastructure layer for hardware companies | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [Dipole Labs](https://dipolelabs.com/) | AI-controlled optical switching for AI clusters | adjacent | no board linked from its site (8 pages) or found under its name |
|  | [Dispatch](https://dispatch.space/) | Satellites for Manufacturing in Space | adjacent | uses YC Work at a Startup, which phlux has no reader for · hiring on [YC](https://www.ycombinator.com/companies/dispatch/jobs) |
| **new** | [Dualizer](https://dualizer.com) | Agentic physics simulation that debottlenecks manufacturing | adjacent | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/dualizer/jobs) |
|  | [Ekho Labs](https://ekholabs.com/) | World Model for Freight | adjacent | site blocked: Cloudflare bot wall on https://ekholabs.com/careers |
|  | [Enhanced Radar](https://www.enhancedradar.com/) | AI systems for aviation | adjacent | no board linked from its site (8 pages) or found under its name |
|  | [Enlightra](https://www.enlightra.com/) | Multicolor lasers for ultrafast data transmission | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [EPIC AEROSPACE](http://epic-aerospace.com) | Last-mile delivery for satellites. | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [Ethos Space Resources](https://ethos-space.com) | We make silicon on the Moon, to power everything in space. | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [Exosat](https://www.exosat.com) | Building a neutral, sovereign alternative to Starlink | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [F4 Industries](https://f4.dev/) | The GD&T Analysis Platform for Engineering Drawings | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [Farcast](https://www.farcast.com/) | We build advanced satcom user terminals | adjacent | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/farcast/jobs) |
|  | [Frontier Computing](https://frontier.site) | Frontier grows scalable biological brains as an ML training substrate | adjacent | no board linked from its site (8 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/frontier-computing/jobs) |
|  | [GBatteries](https://www.gbatteries.com) | Enabling li-ion batteries to charge ultra fast without compromising… | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [Godela](http://godela.ai) | AI Physics Engine to replace simulations and prototypes | adjacent | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/godela/jobs) |
|  | [GroundControl](https://rungroundcontrol.com/) | Vertical AI for highly-regulated manufacturing | adjacent | rippling 'groundcontrol' could not be read: 403 Client Error: Forbidden for url: https://ats.rippling.com/api/v2/board/groundcontrol/jobs?page=0&pageSize=100 · hiring on [YC](https://www.ycombinator.com/companies/groundcontrol/jobs) |
|  | [GRU Space](https://gru.space) | Moon Hotel -> The Intergalactic Construction Company of Earth | adjacent | uses YC Work at a Startup, which phlux has no reader for · hiring on [YC](https://www.ycombinator.com/companies/gru-space/jobs) |
|  | [HABU](https://buildhabu.com) | AI-native real estate developer | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [HEO Robotics](https://www.heo-robotics.com/) | We visually monitor space objects for governments and defense | adjacent | uses Breezy HR, which phlux has no reader for |
|  | [Humane Genomics](https://humanegenomics.com) | A platform to make artificial viruses as cancer therapeutics. | adjacent | no board linked from its site (8 pages) or found under its name |
|  | [Induction Labs](https://inductionlabs.com) | Building intellectually curious AI | adjacent | no board linked from its site (8 pages) or found under its name |
|  | [Inflection Space Systems](https://inflection-space.com/) | Mass Manufacturing Satellites | adjacent | rippling 'inflection-space' could not be read: 403 Client Error: Forbidden for url: https://ats.rippling.com/api/v2/board/inflection-space/jobs?page=0&pageSize… · hiring on [YC](https://www.ycombinator.com/companies/inflection-space-systems/jobs) |
|  | [Instinct Space](https://www.instinct-space.com/) | Building lunar landers | adjacent | no board linked from its site (8 pages) or found under its name |
|  | [Integrated Reasoning](https://integrated-reasoning.com) | Faster processors for solving NP-complete problems | adjacent | no board linked from its site (7 pages) or found under its name |
| **new** | [Junction Bioscience](https://www.junction.bio/) | Industrializing structural biology | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [Keres](https://www.keresaero.com/) | Kill the drone, keep the jet. Reusable, unmanned, jet fighters. | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [Kilobaser](https://www.kilobaser.com) | Desktop DNA Printer. The Nespresso Machine for DNA. | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [Liquid Energy](https://www.liquidenergy.world) | Self contained solar-powered AI inference modules: the NanoDC | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [Maritime Fusion](https://maritimefusion.com) | Fusion reactors for ships | adjacent | gusto 'maritime-fusion-34d86452-e58d-44d8-86b9-39b654807910' could not be read: 403 Client Error: Forbidden for url: https://jobs.gusto.com/boards/maritime-fus… · hiring on [YC](https://www.ycombinator.com/companies/maritime-fusion/jobs) |
|  | [Meteoric](https://meteoric.earth/) | Drones that clear clouds over solar farms and weaken hurricanes | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [Mindstate Design Labs](http://mindstate.design) | Programmable biology company for psychoactive effect design | adjacent | rippling 'mindstate-design-labs' could not be read: 403 Client Error: Forbidden for url: https://ats.rippling.com/api/v2/board/mindstate-design-labs/jobs?page=… |
|  | [Navier AI](http://navier.ai) | Agent-Driven Engineering | adjacent | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/navier-ai/jobs) |
|  | [Ndea](https://ndea.com) | Building AGI that can innovate. | adjacent | no board linked from its site (8 pages) or found under its name |
|  | [NearWave](http://nearwave.co) | Helping physicians select the right therapy for breast cancer patients | adjacent | site unreachable: http://nearwave.co/ unreachable (ConnectTimeout) |
|  | [NetworkOcean](https://networkocean.com/) | We build floating solar data centers | adjacent | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/networkocean/jobs) |
|  | [NODI Energy](https://www.nodienergy.com) | Unlocking grid capacity for data centers in months, not years | adjacent | no board linked from its site (7 pages) or found under its name |
| **new** | [Olympus Auto](https://olympus.auto) | Building timeless electric cars and open-source EV platforms. | adjacent | uses YC Work at a Startup, which phlux has no reader for · hiring on [YC](https://www.ycombinator.com/companies/olympus-auto/jobs) |
|  | [Optifye.ai](https://www.optifye.ai) | AI cameras for workforce monitoring | adjacent | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/optifye-ai/jobs) |
|  | [Orca Aerospace](https://orcaaerospace.com/) | AI satellite operators that live onboard the vehicle | adjacent | no board linked from its site (8 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/orca-aerospace/jobs) |
|  | [Palitronica Inc](https://palitronica.com) | Detect cyber attacks on critical physical infrastructure | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [Photonium](https://www.photoniumoptics.com/) | AI-Powered Optical Consulting & Software | adjacent | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/photonium/jobs) |
|  | [Piris Labs](https://pirislabs.io/) | The Networking Layer of AI | adjacent | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/pirislabs/jobs) |
|  | [Potion](https://www.potion.ai) | AI for product formulation | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [Prime Lightworks](http://www.primelightworks.com) | Prime Lightworks Inc. manufactures electric propulsion systems for… | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [RATLOG](https://www.ratlog.space/) | Reusable heavy-lift rockets with $3.8B in reservations | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [Reditus Space](https://www.reditus.space/) | Reusable Satellites | adjacent | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/reditus-space/jobs) |
| **new** | [Resin Technologies](https://resintechnologies.com/) | Resin is an AI-enabled electronics firm | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [Revoy](https://www.revoy.com) | Make diesel semi trucks hybrid-electric | adjacent | no board linked from its site (8 pages) or found under its name |
|  | [rex.fit](https://www.rex.fit) | Automating nutrition tracking. | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [Rise Reforming](https://rise-reforming.com/home) | We turn waste gases into supply-secure chemicals | adjacent | no board linked from its site (7 pages) or found under its name |
| **new** | Rook Space | Unlocking fast laser downlink for satellites | adjacent | no website, and no board found under its name |
|  | [Saccade](https://saccade.health) | Building the Earliest Test for Alzheimer's Biomarkers | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [SigmanticAI](https://www.sigmanticai.com) | The Cursor for Chip Design - Delivering Silicon-Ready Chip Designs… | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [Singularity](https://www.singularityus.com/) | Building and Protecting an Exciting Future | adjacent | rippling 'singularity-defense' could not be read: 403 Client Error: Forbidden for url: https://ats.rippling.com/api/v2/board/singularity-defense/jobs?page=0&pa… |
|  | [SiPhox Health](https://www.siphoxhealth.com) | Nespresso for home blood testing | adjacent | no board linked from its site (8 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/siphox-health/jobs) |
|  | [Skymerse](https://skymerse.com) | Autopilot for Flight Operations | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [spotLESS Materials](https://www.industry.spotlessmaterials.com) | Repellent coatings without PFAS | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [Starcloud](https://www.starcloud.com/) | Data centers in space | adjacent | site blocked: Cloudflare bot wall on https://www.starcloud.com/jobs · hiring on [YC](https://www.ycombinator.com/companies/starcloud/jobs) |
| **new** | [STASIS](https://www.wearstasis.com/) | Smart glasses reading the brain via eye movements | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [Statiq.](https://statiq.in/) | India's Largest EV charging network | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [Steinmetz](https://steinmetzmotors.com/) | Next-Generation Power Electronics | adjacent | uses YC Work at a Startup, which phlux has no reader for · hiring on [YC](https://www.ycombinator.com/companies/steinmetz/jobs) |
|  | [Stralis Aircraft](https://stralis.aero/) | Emission free hydrogen electric aircraft | adjacent | no board linked from its site (8 pages) or found under its name |
|  | [SubVysion](https://subvysion.com) | Autonomous rovers to make the ‘Google Maps’ of underground utilities | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [Tesseract](http://tesseract.space) | Tesseract builds better thrusters for modern satellites | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [The Subvocal Company](https://subvocal.company) | Talk to your computer without making a sound | adjacent | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/the-subvocal-company/jobs) |
|  | [TransAstra Corporation](https://www.transastra.com) | Orbital logistics: Unleashing space industry, from Earth to asteroids | adjacent | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/transastra-corporation/jobs) |
|  | [Ukama](http://www.ukama.com) | Empowering anyone to build cellular network | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [Ultralight](https://ultralig.ht) | Universal, Pure-GPU HTML Renderer | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [VedaBio](https://www.vedabio.com) | CRISPR powered Diagnostics with results in minutes. | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [Vena Vitals](http://venavitals.com) | A small sticker that monitors blood pressure continuously | adjacent | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/vena-vitals/jobs) |
|  | [Viraj Aero](https://www.viraj-aero.com/) | Gas turbines for data-centers | adjacent | no board linked from its site (8 pages) or found under its name |
|  | [Visibl Semiconductors](https://visiblsemi.com) | Custom silicon for power electronics | adjacent | uses YC Work at a Startup, which phlux has no reader for · hiring on [YC](https://www.ycombinator.com/companies/visibl-semiconductors/jobs) |
|  | [Vorelios](https://vorelios.com) | AI that can engineer anything in the physical world | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [Wright Electric](http://www.weflywright.com) | Boeing for electric planes | adjacent | no board linked from its site (7 pages) or found under its name · hiring on [YC](https://www.ycombinator.com/companies/wright-electric/jobs) |
|  | [Wyvern](http://www.wyvern.space) | High-res hyperspectral pictures of Earth from space | adjacent | no board linked from its site (8 pages) or found under its name |
|  | [Zelos Cloud](https://zeloscloud.io) | The Data Platform for Mission‑Critical Systems | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [Zephyr Fusion](https://www.zephyrfusion.com) | Powering tomorrow's industrial revolution in space | adjacent | no board linked from its site (7 pages) or found under its name |
|  | [Zettascale Computing](https://zscc.ai) | Chips for frontier AI | adjacent | uses YC Work at a Startup, which phlux has no reader for · hiring on [YC](https://www.ycombinator.com/companies/zettascale-computing/jobs) |

## Already tracked (17)

Skipped because they match a `companies.csv` row.
These are in `companies.csv` but not in `lists/robotics.json`, so the bot never reads them:

- Stoke Space (row Stoke Space: same name, 'Stoke Space')

<details><summary>All skipped candidates</summary>

- Beyond Reach Labs → Beyond Reach Labs (same name, 'Beyond Reach Labs')
- Boost Robotics → Boost Robotics (same name, 'Boost Robotics')
- Corvus Robotics → Corvus Robotics (same name, 'Corvus Robotics')
- Cosmic Robotics → Cosmic Robotics (same name, 'Cosmic Robotics')
- Encord → Encord (same name, 'Encord')
- Gecko Robotics → Gecko Robotics (same name, 'Gecko Robotics')
- Icarus → Icarus (same name, 'Icarus')
- JITX → JITX (same name, 'JITX')
- May Mobility → May Mobility (same name, 'May Mobility')
- Multiply Labs → Multiply Labs (same name, 'Multiply Labs')
- Pyka → Pyka (same name, 'Pyka')
- Relativity Space → Relativity (same name, 'Relativity')
- Relling → Relling (same name, 'Relling')
- Stoke Space → Stoke Space (same name, 'Stoke Space')
- Tuesday Labs → Tuesday Labs (same name, 'Tuesday Labs')
- Ultra → Ultra (same name, 'Ultra')
- Weave Robotics → Weave Robotics (same name, 'Weave Robotics')

</details>
