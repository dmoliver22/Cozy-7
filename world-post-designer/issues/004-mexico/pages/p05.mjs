// Issue 004 · page 5 · UNDER THE CITY · II: the sinking city, and the morning of 19 September 1985.
// Facts: research_notes/verify-p4-p5.md §5–12 and city-metro-temple-sinking-tenochtitlan.md (Chaussard et al. 2021, abstract: constant since
// at least 1950, up to 50 cm/yr, up to 30 m more over ~150 years, "almost fully irreversible" (snippet only, so paraphrased, not quoted); Cigna & Tapete 2021: nearly 40 cm/yr, 2014–20;
// Carrillo, snippet only, so "the late 1940s"; cathedral 2.4 m between the west tower and the apse (ISSMGE 1997 snippet) differential settlement by October 1989, underexcavation 1993–98 undid most of 65 years' tilt).
// Read directly: en.wikipedia "Angel of Independence" (16 September 1910; nine steps, fourteen added; NASA PIA26709 says the same),
// "Mexico City Metropolitan Cathedral" (the work "ensured that the cathedral will sink uniformly"), "Enrico Martínez" (1607 drainage;
// the 1629 flood). Depth conflicts (Wikipedia two metres; Mayer 1844, read directly, "upwards of three feet", canoes for five years, 1629–34),
// so no depth is printed. World Monuments Fund listing cut: Wikipedia-only and 1990s, not 1989. 1985: the NOAA NCEI natural-hazards image records for event 13, read from
// the downloaded JSON (Hospital Juárez: nine storeys, 400 trapped in the maternity wing, "notably infants", survivors brought out "as late
// as ten days after"; three hospitals, some 1,200 buried; about 60% of failed buildings 6–15 storeys; Torre Latinoamericana 44 floors,
// 200 piles about 35 m, almost undamaged, as in 1957; the communications building; schools, "before school had started"; clay
// "amplified the seismic waves"). USGS: M8.0, 13:17:47 UTC (7:17 a.m. local). Deaths: about 5,000 certified (AJPH 1986, via Wikipedia).
// Newborns and the Topos: press-level, so worded loosely. 2017: en.wikipedia "2017 Puebla earthquake" (read directly).
// Layout: the two stories down the left four columns; the explainer drawing down the right two, full height.

const X = [10, 62.67, 115.33, 168, 220.67, 273.33];
const W2 = 101.33, W4 = 206.67;

const sinking = `The lake the Spaniards found in 1519 did not go quietly. The city they built on the ruins of Tenochtitlan flooded again and again, and in 1607 the engineer Enrico Martínez began a tunnel to carry the water out of the valley. It was not enough. In 1629 the city flooded so badly that for five years canoes were the only way along many of its streets. Drains and canals followed, century after century, until most of the lake was gone and the city had spread across its bed.
What the city stands on now is that bed: clay, soft and soaked with water like a sponge. Below the clay lie layers of sand and gravel that hold water too, and the growing city has drunk from them through its wells. Every litre pumped out of the sand lets a little water seep down out of the clay above it, and the clay settles. A squeezed sponge swells again when you wet it. This clay does not: a study of more than a century of measurements, published in 2021, found that almost none of the sinking can be undone.
People noticed long ago, and in the late 1940s the engineer Nabor Carrillo showed that the pumping was the cause. The wells kept pumping, because the city kept growing. The 2021 study found the ground going down at a rate that has hardly changed since at least 1950, reaching half a metre a year in the worst places, and radar satellites measuring the ground from 2014 to 2020 found districts in the east of the city going down by nearly forty centimetres a year. If nothing changes, the study estimated, parts of the city could sink as much as thirty metres more over the next century and a half, before the clay is squeezed as tight as it will go.
You can see it in the buildings. Heavy buildings on ordinary foundations go down with the ground, and not always evenly. The cathedral on the Zócalo has been settling into the clay since it was built, faster at some points than at others. By October 1989 the foot of its west tower stood 2.4 metres lower than the far end of the church. Between 1993 and 1998 engineers sank shafts into the ground and drew soft clay out from under the parts that had sunk least, so that they would come down to meet the rest. The work undid most of the tilt the cathedral had gained in the previous sixty-five years. It still goes down with the rest of the city. Across the old centre the white marble Palacio de Bellas Artes, begun in 1904, started going down into the clay before it was even finished.
Some structures do the opposite: they stay put, and the ground falls away around them. The Angel of Independence, the golden Victory on her column on the Paseo de la Reforma, was unveiled on 16 September 1910, a hundred years after the start of the War of Independence, with nine steps up to its base. Fourteen more have had to be added since, as the street has sunk around it.
The lake has not gone. It is still there under the streets, being squeezed, and on the morning of 19 September 1985 it showed what else it could do.`;

const quake = `At 7:17 on the morning of Thursday 19 September 1985, a great earthquake broke the sea floor off the coast of Michoacán, more than 350 kilometres west of the capital. The US Geological Survey put it at magnitude 8.0. About two minutes later the waves reached Mexico City, where people were on their way to work, and the old lake bed did what a bowl of jelly does when you knock the table: it shook far harder than the firm ground around it. The soft clay, a US government record of the disaster says, “amplified the seismic waves”.
What fell was not what anyone would have guessed. Many low old buildings stood. So did the tallest: the 44-storey Torre Latinoamericana, built to resist earthquakes on 200 piles driven about 35 metres down to firm ground, came through almost undamaged, as it had in an earthquake in 1957. The buildings that failed were in between. Of the buildings that collapsed or were badly damaged, about 60 per cent had between six and fifteen storeys. They swayed at the same rhythm as the shaking ground, and every swing pushed them further, like a child on a swing pushed in time. Buildings on street corners, shaken from two sides at once, suffered badly, and neighbours built too close together hammered each other. Where the ground gave way, one six-storey building sank more than a metre into it, while buildings standing on piles were left sticking up as the ground dropped around them. The twelve-storey building of the Ministry of Communications and Transport, which held the country’s main microwave transmitter, lost its top, and for a while Mexico City could hardly speak to the rest of the world. Many school buildings fell; it was early, and school had not started.
Three of the city’s largest hospitals partly collapsed, burying some 1,200 people. At the Hospital Juárez, a nine-storey concrete building, the floors came down one on another, and four hundred staff and patients were trapped in the maternity wing, among them newborn babies.
The official count of the dead was about five thousand. Other estimates run far higher, and the true number will never be known. Yet the engineers who came to study the damage were careful to say that most of the city had stood: many tall buildings built to the rules performed well, and taken as a whole, they wrote, its million or so buildings had done very well for an earthquake so large and so long. The ones that fell were the ones that matched the ground.
What people remember just as well is what came next. Neighbours, students, shop workers and strangers went into the ruins with their bare hands, with buckets and crowbars, passing the rubble back along lines of people. Young volunteers who wriggled into the gaps became known as los Topos, the Moles, and later they formed a rescue brigade of their own. At the Hospital Juárez rescuers tunnelled between the fallen floors, and they were still bringing people out alive ten days after the earthquake. From the ruined maternity wards more than a dozen newborn babies were carried out alive, some after a week or more under the concrete. The newspapers called them the miracle babies.
Mexico took to holding an earthquake drill every 19 September, in memory of 1985. On 19 September 2017, thirty-two years to the day, a little more than two hours after the drill, another great earthquake struck, centred near Puebla, and buildings fell in the capital again. The lake is still under the city. It is why the ground sinks, and it is why, on those September days, the ground shook.`;

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'UNDER THE CITY · II', sub: 'The lake that is still there' } },

    // the sinking city
    { add: { type: 'headline', x: 10, y: 38, w: W4, h: 13, size: 28, leading: 1.0, text: 'The city is sinking into the lake it drained' } },
    { add: { type: 'deck', x: 10, y: 52, w: W4, h: 13, size: 12, text: 'Mexico City stands on the wet clay of an old lake bed. As water is pumped out from underneath, the clay squeezes down, and in places the ground drops by more than thirty centimetres a year.' } },
    { add: { type: 'body', x: 10, y: 67, w: W4, h: 129, columns: 4, size: 9.5, dropcap: true, text: sinking } },
    { add: { type: 'rule', x: 10, y: 200, w: W4, h: 1, thickness: 0.6 } },

    // 19 September 1985
    { add: { type: 'dateline', x: 10, y: 204, w: W4, h: 7, place: 'MEXICO CITY', date: '19 SEPTEMBER 1985' } },
    { add: { type: 'headline', x: 10, y: 213, w: W4, h: 13, size: 28, leading: 1.0, text: 'The morning the old lake shook' } },
    { add: { type: 'deck', x: 10, y: 227, w: W4, h: 13, size: 12, text: 'An earthquake far away on the Pacific coast set the soft clay under the capital shaking. The middle-sized buildings fell, and the people of the city dug out their neighbours with their hands.' } },
    { add: { type: 'image', x: 10, y: 242, w: W2, h: 72, img: 'p05-collapse',
      caption: 'A 21-storey steel-framed office building that fell; the tower behind it stood.',
      credit: 'PHOTOGRAPH: E. V. LEYENDECKER, US GEOLOGICAL SURVEY · NOAA NCEI' } },
    { add: { type: 'image', x: X[2], y: 242, w: W2, h: 72, img: 'p05-juarez',
      caption: 'The Hospital Juárez. Rescuers tunnelled between its fallen floors for days.',
      credit: 'PHOTOGRAPH: E. V. LEYENDECKER, US GEOLOGICAL SURVEY · NOAA NCEI' } },
    { add: { type: 'body', x: 10, y: 318, w: W4, h: 147, columns: 4, size: 9.5, dropcap: true, text: quake } },

    // the explainer, down the right
    { add: { type: 'image', x: X[4], y: 38, w: W2, h: 427, img: 'p05-lakebed', fit: 'contain',
      caption: 'Drawn for this page; not to scale.',
      credit: 'DRAWING: THE WORLD POST' } },
    { add: { type: 'rule', x: X[4] - 2.5, y: 38, w: 1, h: 427, orientation: 'v', thickness: 0.3 } }
  ]
};
