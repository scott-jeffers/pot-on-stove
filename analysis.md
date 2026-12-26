# Pot on Stove: turn the knob left or right?

Plain-text version of https://scott-jeffers.github.io/pot-on-stove/ with the same claims, grades and sources.

**Short answer:** use the big pot, centered on the inner ring, with the knob turned left.

Setup: the front-left burner of a Kenmore Elite glass-top electric range. Turning the knob left lights the inner ring. Turning it right lights both rings.

## Verdict

- **Fastest boil: Big pot, turned right, but only just.** The pot matters far more than the knob. Right may save about half a minute on 3 cups, or nothing. It could use around 44% more electricity to do it.
- **Safest: Big pot, turned left.** It leaves about 4 square inches of bare hot glass instead of 54. With no pot, the only safe setting is Off.
- **Least wear: Big pot, turned left.** The pot absorbs the heat and the outer coil rests. The direction is sensible, but the size of the benefit is unproven.

| Setup | Speed | Safety | Wear |
|---|---|---|---|
| Big pot, left | 2nd, close | Best | Best |
| Big pot, right | 1st, barely | Worse | Slightly worse |
| Small pot, left | 4th | Fair | Fair |
| Small pot, right | 3rd | Poor | Poor |
| No pot, left | Never | Avoid | Avoid |
| No pot, right | Never | Worst | Worst |

### Does it really matter?

- **For speed, hardly.** The difference is about 10% by our estimate and could be zero.
- **For safety, somewhat.** Turning right leaves much more bare hot glass, but the overall risk is low and nobody has shown that it causes more injuries. It matters most around small children.
- **For wear, probably a little.** Left is the sensible choice, but nobody has measured the difference.

Turn right when the pan's flat base is wider than about 10 inches. Kenmore allows half an inch of overhang all round, so the 9 inch ring suits pans up to about 10 inches. Beyond that, the outer ring has something to heat.

## Numbers from our heat model

These are estimates, not measurements. Ranges are low to high.

| Setup | Rated W | W into pot, middle (range) | W under bare glass | Bare hot glass, sq in | Minutes for 3 cups, middle (range) | Minutes for 2 litres, middle |
|---|---|---|---|---|---|---|
| Big pot, left | 1700 | 970 (794 to 1151) | 111 | 4 | 5.0 (4.3 to 6.2) | 12.5 |
| Big pot, right | 2700 | 1072 (794 to 1385) | 1111 | 54 | 4.6 (3.5 to 6.2) | 11.3 |
| Small pot, left | 1700 | 487 (329 to 670) | 1042 | 39 | 9.0 (6.5 to 13.3) | 23.8 |
| Small pot, right | 2700 | 522 (329 to 751) | 2042 | 88 | 8.4 (5.8 to 13.3) | 22.2 |
| No pot, left | 1700 | 0 (0 to 0) | 1700 | 64 | never | never |
| No pot, right | 2700 | 0 (0 to 0) | 2700 | 113 | never | never |

Speed gain from turning right: big pot 10.5% (range 0 to 29%), small pot 7% (range 0 to 24%).

Method: heat into the pot = (share of rated watts that a matched pot receives: 0.5, 0.6 or 0.7) x (inner-ring watts under the pot) + (share of bare-glass rays that hit the pot wall) x (share the wall absorbs: 0, 0.35 or 0.8). Boiling means 20 to 100 °C, including heating the pot. Code: https://github.com/scott-jeffers/pot-on-stove/blob/main/build/model.py

## Claims, graded

Strong: several good sources agree, or it is simple geometry. Moderate: good reasoning or one decent source, with a named gap. Weak: mostly our estimate.

### The setup

- **[Strong] Left heats the inner ring only. Right heats both rings.** Kenmore's manual for sibling ranges says so in words: counter-clockwise is the inner element, clockwise is both. The symbols on this knob match. We don't know the exact model number. Sources: [1], [3].
- **[Moderate] The rings are about 9 and 12 inches across. The big pot is about 8.7 inches and the small pot about 5.6.** We corrected the photos for camera angle. The rings came out at a 0.78 ratio, close to a standard 9/12 inch element (0.75). The litre marks inside the big pot independently suggest about 8.3 inches. A tape measure would settle it. Sources: [5], [6].
- **[Weak] The inner ring is about 1,700 W and both rings together are about 2,700 W.** Those are the ratings of one 9/12 inch element sold for many Kenmore 790 ranges. This stove may differ, and another listing for the same part says up to 3,000 W. Every watt and minute on this page depends on it. Sources: [5], [6].

### Where the heat goes

- **[Strong] Most heat goes straight up through the glass as radiation. Little spreads sideways.** An independent lab and the glass maker agree. The glass conducts poorly, about 1.6 W/m·K, so heat beside the pot mostly stays beside the pot. Sources: [7], [14], [15].
- **[Strong] A pot smaller than the glowing area wastes heat.** Kenmore says a pan with red glow showing around it is too small, and Utah State says undersized pans waste energy. In a dissertation's cooking trials, better pan fit went with lower energy use, though the correlation was modest (r = -0.24). Sources: [1], [11], [9].
- **[Moderate] How much is wasted roughly follows the uncovered area.** The popular figure is that a 6 inch pan on an 8 inch burner wastes over 40% of the heat. The uncovered area there is 44%, so that figure may be geometry and not a separate measurement. We use the same rule. Sources: [10].
- **[Moderate] Even a well-matched pot gets only about 50 to 70% of the element's rated watts.** We worked this out from lab boil times on a glass-top range: 62% with 12 lb of water and 51% with 5 lb. A Danish lab measured 58% for 1 kg. Those tests used other stoves. Sources: [7], [8].

### Fastest boil

- **[Strong] The big pot boils the same water faster than the small pot, on either setting.** It covers about 2.4 times as much of the inner ring. The direction is simple geometry backed by the sources above. Our estimate of nearly twice as fast is less certain than the direction. Sources: [11], [9], [10].
- **[Moderate] Turning right adds little speed with either pot.** Both pots fit inside the inner ring, so the outer ring heats bare glass. It can help only by warming the pot's sides. This follows from the measured sizes, but nobody has timed it on this stove. Sources: [1], [11].
- **[Weak] Right is about 10% faster with the big pot and 7% faster with the small one.** This is our own model. The honest range is 0 to about 30% for the big pot and 0 to about 25% for the small one. It rests on a guess about how much sideways heat shiny steel absorbs. Sources: our own estimate or photo reading.
- **[Moderate] A lid is an easier win than the knob.** Covering a pot is standard energy advice, and the Danish study also says it cuts losses. We found no measurement for these pots. Sources: [10], [8].

### Safest

- **[Strong] Bare glass over a lit ring can burn skin on the briefest touch.** The one-second burn threshold for glass and ceramic is about 80 °C (176 °F). Cooktop glass can pass 500 °C (930 °F). Sources: [17], [14], [13].
- **[Strong] Turning right leaves far more bare hot glass: about 54 square inches instead of 4 with the big pot.** This is geometry from the ring and pot sizes. The exact figures could shift by several square inches, but the gap is too large for that to matter. Sources: [1].
- **[Weak] Turning right leads to more injuries.** More hot glass should mean more chances to touch it, but we found no injury data that compares ring settings or pan sizes. The overall risk is low: about 15,700 US emergency room visits a year for touching a hot range or oven, or roughly 1 per 8,000 homes. Burns treated at home are not counted. Sources: [22], [23].
- **[Strong] Small children really do get burned this way.** In one hospital study, hobs caused 27% of the contact burns that under-fives got from touching hot items at home (76 of 277). A second study also names hobs and oven doors as common causes. Neither compared ring settings. Sources: [18], [19].
- **[Moderate] The small pot's handle sits over the outer ring, so turning right heats the air right under it.** The photo shows it. We have no source or measurement for how hot that grip gets. Sources: our own estimate or photo reading.
- **[Strong] Leaving the stove unattended matters more than the knob direction.** Unattended cooking is the leading cause in national fire data: 37% of the larger cooking fires. Electric ranges also have 2.5 times the reported fire rate of gas. Sources: [21], [20].
- **[Strong] Never heat the burner with no pot, and keep things off the glass.** The manual says to put the pan down before turning the burner on, and warns about foil, plastic, towels and wooden items near the elements. These photos show foil, a wooden board and cloth close by. Sources: [1], [2].

### Least wear and tear

- **[Strong] A pot that is too small makes the element switch on and off more often.** Kenmore and Frigidaire both say this. A built-in limiter cuts power when the glass gets too hot, even on Hi. Sources: [1], [4].
- **[Weak] That extra switching shortens the stove's life.** It makes engineering sense, and the wire maker lists temperature cycling among the things that affect element life. We found no test showing how many years it costs. Sources: [16].
- **[Moderate] The glass itself should cope with either setting while the limiter works.** A GE patent says glass-ceramic tolerates temperatures below about 600 °C indefinitely, but only a few hours above 725 °C. Another patent puts limiters at about 560 °C. These describe similar glass, not this exact panel. Sources: [12], [13].
- **[Moderate] Turning left puts no hours on the outer coil.** It is off, so it cannot wear. The size of the benefit is unknown, and both coils are sold as one part, so if either fails you replace both. Sources: [5].
- **[Moderate] A pot that overhangs the lit ring can trap heat and shorten element life.** Kenmore's limit is half an inch of overhang and Utah State's is one inch. This big pot fits when centered. In the photo it sits about an inch forward, so center it. Sources: [1], [11].
- **[Moderate] The marks in the photos come from grit, dragging and baked-on spills, not from the knob.** The manual blames coarse particles such as salt for scratches, and says melted sugar can pit the glass for good. We are judging the marks from photos only. Sources: [1], [3].

## Test it yourself

1. Put 3 cups of cold tap water in the big pot and center it.
2. Start with a cool burner. Turn left to Hi and time it to a rolling boil.
3. Let everything cool fully, refill with fresh cold water, then repeat turned right.
4. If right wins by more than 30%, our model is wrong. Under a minute means the knob hardly matters.

## What we don't know

- We don't know the exact model or its wattages.
- Nothing here was timed or measured on this stove.
- Pot sizes come from photos, and wall heights and weights are estimates.
- The middle times ignore the first minute or so while the element warms up, so real times will run longer.
- Limiter behavior varies. If it cuts in with the small pot, real times would be longer than shown.

## Photos

- Big pot on the burner: https://scott-jeffers.github.io/pot-on-stove/img/big.jpg
- Small pot on the burner: https://scott-jeffers.github.io/pot-on-stove/img/small.jpg
- Bare burner: https://scott-jeffers.github.io/pot-on-stove/img/none.jpg
- Knob turned left: https://scott-jeffers.github.io/pot-on-stove/img/knob-left.jpg
- Knob turned right: https://scott-jeffers.github.io/pot-on-stove/img/knob-right.jpg

## Sources

1. Kenmore / Sears. Electric Range Use & Care Guide, models 790.9405, 9419, 9618, 9619. (Manufacturer manual, sibling models) https://c.searspartsdirect.com/mmh/lis_pdf/OWNM/1705081L.pdf
2. Kenmore / Sears. Kenmore Elite Electric Range Use & Care Guide, model 790.9912. (Manufacturer manual, sibling model) https://c.searspartsdirect.com/mmh/lis_pdf/OWNM/L0606471.pdf
3. Kenmore / Sears. Kenmore Elite Double Oven Range Use & Care Guide. (Manufacturer manual, sibling model) https://m.media-amazon.com/images/I/B1ZxDpwKXLS.pdf
4. Frigidaire. Why does my surface element appear to go on and off on my ceramic glass cooktop?. (Manufacturer support page) https://www.frigidaire.ca/Owner-Centre/FAQs/Cooking/RangesStoves-WallOvens-Cooktops/electric-and-induction/why-does-my-surface-element-appear-to-go-on-and-off-on-my-ceramic-glass-cooktop/
5. Parts Town. Frigidaire 316282101 dual surface element, 12 in / 9 in, 1700/2700 W. (Parts listing) https://www.partstown.com/frigidaire/fri316282101
6. PartSelect. Radiant dual surface element 316282101, 9 in / 12 in, with compatible Kenmore 790 models. (Parts listing) https://www.partselect.ca/PS6012254-Frigidaire-316282101-Radiant-Dual-Surface-Element-9inch-12inch.htm
7. Frontier Energy for SMUD (2019). Residential Cooktop Performance and Energy Comparison Study, report 501318071-R0. (Independent lab test) https://cao-94612.s3.amazonaws.com/documents/Induction-Range-Final-Report-July-2019.pdf
8. Schjær-Jacobsen, Technical University of Denmark (2009). Energy-efficient cooking: The EffiCooker, report R-215. (University lab test) https://backend.orbit.dtu.dk/ws/files/4128927/byg-r215.pdf
9. DeMerchant, Virginia Tech (1997). User's influence on energy consumption with cooking systems using electricity. (Doctoral dissertation with cooking trials) https://vtechworks.lib.vt.edu/server/api/core/bitstreams/74cb18a8-0e42-4708-ad9b-a6244d535ece/content
10. Penn State, EGEE 102. Lesson 6.8: Cooking. (University course page) https://courses.ems.psu.edu/egee102/node/2407
11. Hawks, Utah State University Extension (1995). Cooktops and Cookware, HI 17. (University extension leaflet) https://digitalcommons.usu.edu/cgi/viewcontent.cgi?article=1521&context=extension_histall
12. General Electric, US Patent 4,740,664. Temperature limiting arrangement for a glass-ceramic cooktop appliance. (Patent) https://patents.justia.com/patent/4740664
13. US Patent Application 2005/0252503. Translucent or opaque colored glass-ceramic article providing a cooking surface. (Patent application) https://patents.google.com/patent/US20050252503A1/en
14. SCHOTT, via Hawco. SCHOTT CERAN: frequently asked questions. (Glass maker's brochure) https://www.hawco.co.uk/content/files/brochures/industrial/schott-ceran-introduction.pdf
15. SCHOTT. Technical details of CERAN. (Glass maker's data page) https://www.schott.com/en-us/products/ceran-p1000315/technical-details
16. Kanthal. Resistance heating alloys for electric appliances: handbook. (Heating-wire maker's handbook) https://www.kanthal.com/globalassets/kanthal-global/downloads/resistance-heating-alloys-for-electric-appliances-handbook_b_eng_lr.pdf
17. Arora, Medora and Pinnangudi, Exponent (2010). Accessible Hot Surfaces and Burn Hazards. (Engineering talk quoting EN 13202 and ASTM C1055) https://ewh.ieee.org/r4/chicago/pstc/content/Accessible-hot-surfaces-and-burn-hazards.pdf
18. Kemp et al., Archives of Disease in Childhood 99(4). Patterns of burns and scalds in children. (Peer-reviewed hospital study) https://adc.bmj.com/content/archdischild/99/4/316.full.pdf
19. Battle et al., Burns & Trauma (2016). Epidemiology of burns and scalds in children presenting to a regional burns unit. (Peer-reviewed hospital study) https://pmc.ncbi.nlm.nih.gov/articles/PMC4964307
20. Ahrens, NFPA (2019). Home Cooking Fires. (National fire statistics) https://www.maine.gov/future/sites/maine.gov.dps.fmo/files/inline-files/nfpa_home_cooking_fires.pdf
21. U.S. Fire Administration. Cooking Fires in Residential Buildings, 2017 to 2019. (National fire statistics) https://usfa.fema.gov/statistics/reports/fire-causes/cooking-fires-residential-buildings-v21i5.html
22. UTMB Health (2022). Non-Fire Cooking Burns. (Summary of CPSC emergency room data, 2013 to 2017) https://www.utmb.edu/utmb/health-blog/2022/11/21/non-fire-cooking-burns
23. U.S. Energy Information Administration. Residential Energy Consumption Survey 2020, table HC3.1. (National household survey) https://www.eia.gov/consumption/residential/data/2020/hc/pdf/HC%203.1.pdf
