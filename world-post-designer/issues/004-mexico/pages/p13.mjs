// Issue 004 · page 13 · THE LONG VIEW: the edge of the Chicxulub crater in NASA's shaded relief of the Yucatán.
// Sources, read directly:
//   NASA/JPL Photojournal PIA03379 and PIA03381 (SRTM, Space Shuttle Endeavour, launched 11 Feb 2000): the Yucatán a limestone
//     plateau with "elevations varying by less than a few hundred meters"; topography greatly exaggerated; green low to white high;
//     the trough "only about 3 to 5 meters (10 to 15 feet) deep and is about 5 km. wide", "so subtle that if you walked across it
//     you probably would not notice it", "a surface expression of the crater's outer boundary"; later limestone eroding near the
//     rim to form the trough and numerous sinkholes (cenotes). (Its "off the coast in the Caribbean" is an error: not repeated.)
//   NASA PIA01723 (SIR-C, 1994): crater buried by 300 to 1,000 m of limestone; springs most abundant near the buried rim.
//   GFZ Potsdam press release, 3 Dec 2001 (on science.nasa.gov): asteroid more than 10 km across, more than 25 km/s, a shallow
//     ocean, "equivalent to 10 thousand times the world's nuclear arsenal", dust blocking sunlight, more than 50% of fauna and
//     flora; crater about 200 km across, centred near Puerto Chicxulub; first identified as a possible impact crater by
//     Camargo-Zanoguera and Penfield for Pemex; drilled unsuccessfully for oil; early-1990s core studies confirmed the impact.
//   Sharpton et al. 1996 (GSA Special Paper 307, NASA NTRS): gravity anomalies recognised around 1948; Pemex drilling from the
//     early 1950s, eight deep holes completed in the mid-1970s, the rocks taken for a volcanic field; Penfield and Camargo (1981);
//     "went virtually unnoticed for almost a decade"; Carlos Byars of the Houston Chronicle; named after the small Maya village
//     of Chicxulub near the centre, where the first exploratory well was drilled.
//   Kring et al. 2017 (GSA Today, Expedition 364): three Pemex wells into the structure, all dry; Hildebrand, Penfield, Kring,
//     Pilkington, Camargo-Z., Jacobsen, Boynton 1991 in Geology; site M0077, 21.45 N 89.95 W, ~20 m water, ~30 km NW of
//     Progreso; L/B Myrtle; drilling 7 April to 26 May 2016; core 505.7 to 1334.7 mbsf, >99% recovery; granite basement,
//     uplifted; 180-200 km crater with an intact peak ring.
//   Kaskes et al. (GSA Bulletin): ~66 million years ago; the almost 100 m suevite sequence deposited within hours, most
//     probably within a day, with the ocean resurge; the 3 cm green marlstone with an iridium anomaly, the final settling of
//     impactor debris within 20 years.
// General knowledge, worded with care: the Alvarez hypothesis of 1980 (named in the GFZ release); birds as the surviving
//   dinosaurs; iridium rare in the crust; few surface rivers in the north of Yucatán; cenotes as the Maya's water and as places
//   people swim.
const X = [10, 62.67, 115.33, 168, 220.67, 273.33];

const story = `Spend a moment with the picture before reading on. It was made from radar readings of the height of the land that the Space Shuttle Endeavour took in February 2000. The Yucatán is a plateau of limestone so flat that, NASA says, its heights vary by less than a few hundred metres, so the mapmakers exaggerated the heights greatly and coloured them, green for the lowest ground and white for the highest.
Now find the faint curve that swings round south of Mérida. The red line runs just inside it. It is a trough only 3 to 5 metres deep and about 5 kilometres wide, so gentle, NASA said, that if you walked across it you probably would not notice it. It is the outer edge of a crater buried under as much as a kilometre of later rock.
It was found by people looking for oil. In the late 1940s, surveys of the area picked up strange rings in the pull of gravity, and from the early 1950s to the mid-1970s Mexico’s state oil company, Pemex, drilled eight deep wells in and around them. The wells that went into the rings came up dry. Far below the surface, among the limestone, the drills struck rocks that were taken at the time for the remains of a buried volcanic field.
In 1981 two of Pemex’s geophysicists, Glen Penfield and Antonio Camargo, made another suggestion: that the rings might be the scar of a huge impact. The timing was striking. The year before, the physicist Luis Alvarez, his son Walter, a geologist, and their colleagues had proposed that a rock from space had wiped out the dinosaurs, and nobody knew where it had landed.
Yet the idea went almost unnoticed for nearly a decade. It took a newspaperman to revive it. Carlos Byars of the Houston Chronicle, who had interviewed the two men in 1981, set the scientists hunting for the crater on its trail, and the old Pemex cores were tracked down. In 1991 a team including Alan Hildebrand, Penfield and Camargo made the case in the scientific journal Geology. Studies of the cores in the early 1990s found the marks of a shock that no volcano could make, and the matter was settled. The crater takes its name from the small Maya village of Chicxulub, near its centre, where the first well was drilled.
What happened has been worked out from the rocks, and the sizes are estimates. About 66 million years ago a rock more than 10 kilometres across, travelling at more than 25 kilometres a second, struck a shallow sea at the tip of the Yucatán. By one estimate, from the GFZ research centre in Germany, it released ten thousand times the energy of all the world’s nuclear weapons. It blasted out a crater about 200 kilometres across and threw dust and gas high into the sky, and the dust blocked out the sun. More than half of all the kinds of animals and plants died out, among them every dinosaur except the birds.
In the spring of 2016 scientists went to look inside. A lift boat, a drilling platform that stands on its own legs, was set down in about 20 metres of water some 30 kilometres north-west of Progreso, at the red dot on the picture. From 7 April to 26 May an international team drilled into the crater’s peak ring, a ring of hills inside the rim, now buried, and brought up a column of rock from between 506 and 1,335 metres below the seabed. More than 99 per cent of it was recovered. It was the first time anyone had drilled into the peak ring.
The cores read like a diary of the first day. Granite from deep in the Earth’s crust had been heaved upwards and dropped into the ring of hills. On top lay almost 100 metres of shattered and melted rock, laid down within hours as the sea rushed back into the hole, and most probably all within a day. Above that is a green band 3 centimetres thick with a spike of iridium, a metal rare in the Earth’s crust but common in asteroids: the last of the dust, which had settled out of the sky within 20 years.
Back on land, look again at the curve. After the crater was buried, NASA’s scientists explained, the newer limestone near its rim wore away faster than the rest, leaving the trough and a scatter of sinkholes along it: the cenotes. In a land with almost no rivers above ground, cenotes were the Maya’s wells, and people swim in many of them. Float in one of those on the curve south of Mérida and you are swimming at the edge of the crater that ended the age of the dinosaurs.`;

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'THE LONG VIEW', sub: 'The edge of a crater, seen from space' } },
    { add: { type: 'image', x: 10, y: 38, w: 312, h: 280.7, img: 'p13-crater', fit: 'contain',
      caption: 'The north of the Yucatán, mapped by radar from the Space Shuttle Endeavour in 2000, with the heights greatly exaggerated: green is the lowest ground, white the highest. The solid red line runs just inside the trough; the dotted line is our rough guess at the rest of the edge, where it is too faint to see or lies under the sea.',
      credit: 'IMAGE: NASA/JPL, SHUTTLE RADAR TOPOGRAPHY MISSION · LINES AND LABELS: THE WORLD POST' } },
    { add: { type: 'headline', x: 10, y: 323, w: 312, h: 14, size: 30, leading: 1.0, text: 'The end of the dinosaurs left a ring you can swim in' } },
    { add: { type: 'deck', x: 10, y: 338, w: 312, h: 7, size: 12, text: 'From space it shows as a curve too gentle to notice on foot. Beneath it lies a crater about 200 kilometres across.' } },
    { add: { type: 'body', x: 10, y: 347, w: 312, h: 118, columns: 6, size: 9.5, dropcap: true, text: story } },
  ],
};
