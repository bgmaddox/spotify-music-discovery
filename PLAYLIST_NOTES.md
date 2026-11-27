# Playlist Notes

Human-readable summaries of each Claude-built playlist — the *why* behind the picks:
the recipe used, how it maps to your taste, and how the tracks are sequenced. The
machine record of exactly which tracks went where lives in `data/discovery_log.jsonl`;
this file is the story version, meant to be read.

Newest first. Each entry: playlist name + link, the recipe/angle, the taste rationale,
the structure, and anything to tweak.

---

## 🤖 Dad's Jukebox
**Link:** https://open.spotify.com/playlist/3HmY17UCj7lJK8b78p9GlX
**Built:** 2026-11-27 · **Recipe:** 6 — Lateral (Last.fm) + 11 — Covers pair + 9 — Energy arc · **47 tracks · 2h50m**

**The brief:** a gift playlist for Dad, who loves Leonard Cohen, George Thorogood, the Beach Boys,
Elvis and that era. It mixes his favorites with new music in the same vein that he probably
hasn't heard.

**Taste rationale.** This is built for someone else, so the taste dump wasn't the filter. The
four favorites are the seeds. Last.fm `similar_artists` on each gave the neighborhood: Cohen →
Townes, Jackson C. Frank, Nick Cave; Thorogood → Fabulous Thunderbirds, Georgia Satellites;
Beach Boys → Dennis Wilson, the Millennium, the Zombies, Jan & Dean; Elvis → Orbison and the
Sun rockabilly crowd. The "new" picks come from two directions. Some are **modern torch-carriers**
(JD McPherson, Nick Waterhouse and Imelda May for Sun-era rockabilly; the Explorers Club, Fleet
Foxes and Allah-Las for Pet Sounds harmony and surf jangle; Bill Callahan, Father John Misty and
Tindersticks for Cohen's baritone; Orville Peck, Chris Isaak and Leon Bridges for the croon;
Larkin Poe, Gary Clark Jr., Seasick Steve and Marcus King for the roadhouse). Others are the
**older names behind the famous ones** (Charlie Feathers, Hound Dog Taylor, whose slide band
Thorogood modeled the Destroyers on, the Millennium, and Jackson C. Frank).

**Structure.** About 15 favorites, 32 finds, with an energy arc that dips and comes back:
- **Sun Records jukebox (1–6):** "Mystery Train" → JD McPherson → Nick Waterhouse → "Little
  Sister" → Charlie Feathers → Imelda May.
- **California (7–16):** "Wouldn't It Be Nice" → Explorers Club "Forever" → "Don't Worry Baby"
  → "Surf City" → Zombies → Fleet Foxes → the Millennium → Allah-Las → "God Only Knows" →
  Dennis Wilson "River Song."
- **Tower of Song (17–27):** "Suzanne" → Townes "Waitin' Round to Die" (live) → "So Long,
  Marianne" → "Blues Run the Game" → Callahan "Drover" → "Into My Arms" → "Everybody Knows" →
  Tindersticks → FJM "Nancy From Now On" → "You Want It Darker" → Orville Peck "Dead of Night."
- **After midnight (28–31):** "Suspicious Minds" → "In Dreams" → "Wicked Game" → Leon Bridges
  "Coming Home."
- **Roadhouse (32–44):** Bo Diddley's "Who Do You Love" straight into Thorogood's cover (a
  Recipe 11 pair) → Hound Dog Taylor → "Bad to the Bone" → T-Birds → Georgia Satellites →
  Gary Clark Jr. → Larkin Poe → Black Keys → Seasick Steve → Reverend Horton Heat → "One
  Bourbon, One Scotch, One Beer" (8½ minutes, the live-in-the-bar centerpiece) → Marcus King.
- **Encore (45–47):** "Burning Love" → "Good Vibrations" → "Can't Help Falling in Love," which
  is how Elvis closed his shows.

**Verify notes.** 47/47 resolved on the first pass. Every match was spot-checked for title,
album and year. Townes came back as the *Live at the Old Quarter* take, which is the one to
have anyway. Tindersticks "City Sickness" is flagged explicit (a mild word). The discovery
ledger logged 24 genuinely-new artists; `--new-only` skipped 7 that are already in your own
listening (Fleet Foxes, Black Keys, Townes, etc.).

**Cover:** a glowing chrome jukebox at the end of a wooden roadhouse, with the open door looking
out onto a blue surf beach. It combines the roadhouse and the Beach Boys in one room (Occasion
rule; palette amber / jukebox red / sea blue). Cloudflare, seed n/a. FLUX forged a large red
signature bottom-right, so I cropped an 85% square from the top-left and upscaled it.

**Tweaks:** it's long (2h50m). If it's for one sitting, trim the Cohen block (Tindersticks,
FJM) and the Black Keys. To share it with Dad, flip it to public in the Spotify app first (the API
can't), then send him the link. More in the same vein: Dion "The Wanderer," Del Shannon, Leonard
Cohen's son Adam Cohen, Brian Wilson's *SMiLE*, Delbert McClinton.

---

## 🤖 Christmas Time Is Here
**Link:** https://open.spotify.com/playlist/1PNsa81Vu6FJu9EQ68tlRi
**Built:** 2026-11-14 · **Recipe:** 13 — Occasion + 9 — Energy arc · **45 tracks · 2h16m**

**The brief:** built as a pair with the Thanksgiving mix after the Halloween and birthday
playlists went over well. It's a family Christmas mix for the car and the house: kid-safe,
and something for every age.

**Taste rationale.** The household's real December listening is in the merged history.
**A Charlie Brown Christmas** has 118 plays (heaviest in 2021–22, "O Tannenbaum" the top
cut at 16), which makes it one of the top albums overall, so the Guaraldi trio bookends the
mix. Past December sessions also include **Bing Crosby**, both **Trans-Siberian Orchestra** albums,
Mariah's *Merry Christmas*, *Christmas Remixed* (Andy Williams and friends) and **Aloe Blacc's
*Christmas Funk***, and each gets a seat. Library artists who made Christmas records bend
the rest: Stevie, Satchmo, The Band, Dolly, Johnny Cash, Tom Petty.

**Structure.**
- **By the tree (1–8):** "O Tannenbaum" → "White Christmas" → "The Christmas Song" → "'Zat You,
  Santa Claus?" → "Let It Snow" → Ella's "Sleigh Ride" → "Most Wonderful Time" → Judy
  Garland's "Have Yourself a Merry Little Christmas."
- **Car singalong (9–19):** Brenda Lee → "Jingle Bell Rock" → "Run Rudolph Run" → "Little Saint
  Nick" → the Ronettes' "Sleigh Ride" → Darlene Love → Jackson 5 → Stevie's "What Christmas
  Means to Me" → Otis → Aloe Blacc "I Can't Wait for Christmas" → "Christmas in Hollis."
- **Kid zone (20–26):** Guaraldi's "Skating" as the pivot → Rudolph → "Holly Jolly" → Frosty →
  "Mr. Grinch" → the Chipmunks → "Snoopy's Christmas."
- **Pop peak (27–35):** Mariah → "Last Christmas" → "Santa Tell Me" → "Underneath the Tree" →
  "Christmas Tree Farm" → "Step Into Christmas" → "Wonderful Christmastime" → Bublé → TSO's
  "Christmas Eve / Sarajevo 12/24" as the climax.
- **Fireside (36–42):** Kacey's "Ribbons and Bows" → The Band's "Christmas Must Be Tonight" →
  Tom Petty → "Blue Christmas" → Dolly's "Hard Candy Christmas" → Cash's "Little Drummer Boy"
  → Sufjan's "Put the Lights on the Tree."
- **Goodnight (43–45):** "Feliz Navidad" (last singalong) → Bing's "Silent Night" →
  "Christmas Time Is Here (Vocal)."

**Verify notes.** 45/45 resolved and nothing is flagged explicit. Aloe Blacc's title search
matched **"Funky Ass Christmas"**, so I swapped in "I Can't Wait for Christmas" from the same
album. The Beach Boys matched the 1991 remix and Sufjan matched a compilation, so both were
re-pinned to the original albums. Nothing was logged to the discovery ledger because this is
an occasion set.

**Cover:** the same white farmhouse, winding road and stone bridge as the Thanksgiving cover,
now in snow at blue dusk with the lit tree in the window (Occasion rule; palette cold blue /
hearth gold / snow). Cloudflare, seed n/a. It came back with a fake painter's signature
bottom-left ("Ssrin 2019"), so I cropped a 90% square anchored top-right and upscaled it.

**Tweaks:** cut the Chipmunks first if the grown-ups mutiny. Bluey has Christmas
episodes and songs if the kids want more. Other options: the rest of *Christmas Funk*, or
"Christmas Wrapping" by the Waitresses.

---

## 🤖 Over the River — a Thanksgiving mix
**Link:** https://open.spotify.com/playlist/4mxI6gfiv9FBtvuKYgVY1Y
**Built:** 2026-11-14 · **Recipe:** 13 — Occasion + 9 — Energy arc · **39 tracks · 2h17m**

**The brief:** a family Thanksgiving playlist for the car and the house, the companion to
the Christmas mix. It needs to be kid-safe.

**Why this shape.** Very few songs are actually about Thanksgiving, so a strict Recipe 16
filter (every track audibly on-theme) would come up short. Instead, the day's parts carry the
theme: **the drive, family, the food, giving thanks, and the evening**. Every track
fits one of them, and the arc follows the day itself.

**Taste rationale.** Guaraldi's *A Charlie Brown Thanksgiving* cues ("Thanksgiving Theme,"
"Little Birdie") tie it to the household's favorite holiday record. Library anchors are
**Edward Sharpe's "Home"** (Edward Sharpe had 757 plays in the 2013–14 iTunes era), **Bill Withers**, **Sly**,
**Satchmo** and **Neil Young**. "Sunday Candy" is the hip-hop side's grandma song, and it's clean.

**Structure.**
- **The drive (1–9):** "Thanksgiving Theme" → "Country Roads" → "On the Road Again" → "Life Is a
  Highway" (the *Cars* version kids know) → "500 Miles" → Sharon Jones's "This Land Is Your
  Land" → "Wagon Wheel" → "Be Thankful for What You Got" → "Home."
- **Family (10–14):** "Our House" → "We Are Family" → "Grandma's Feather Bed" → "Grandma's
  Hands" → "Sunday Candy."
- **The kitchen (15–23):** "Pass the Peas" → "Green Onions" → "Mashed Potato Time" → Ray Charles
  & James Taylor's "Sweet Potato Pie" → "Jambalaya" → "Banana Pancakes" → "Chicken Fried" →
  "Be Our Guest" → Ratatouille's "Le Festin."
- **Grace (24–32):** "Little Birdie" → Sly's "Thank You" → "Kind & Generous" → "Thank You for
  Being a Friend" → "Count on Me" → "You've Got a Friend in Me" → Coco's "Remember Me (Dúo)"
  → "Gracias a la Vida" → "What a Wonderful World."
- **Pie & singalong (33–36):** Sandler's "The Thanksgiving Song" → "Lean on Me" → "Ain't No
  Mountain High Enough" → "Stand By Me."
- **Evening (37–39):** "Harvest Moon" → George Winston's "Thanksgiving" → "Simple Gifts" (Yo-Yo
  Ma & Alison Krauss).

**Verify notes.** 39/39 resolved and nothing is flagged explicit. "Count on Me" first matched
a compilation, so it was re-pinned to *Doo-Wops & Hooligans*. "Harvest Moon" also appears on
Pumpkin Park Party, which is fine since the audiences don't overlap. Nothing was logged to the ledger (occasion set).

**Lyric check.** "Chicken Fried" mentions a cold beer, and "Be Thankful for What You Got" has
the "gangsta lean" line. Both are radio-clean. "Alice's Restaurant" was deliberately left out:
it's the classic grown-ups' Thanksgiving record, but not one for the kids (the draft-board section).

**Cover:** a white farmhouse up a winding road over a stone bridge, autumn maples in burnt
orange and gold, every window lit, chimney smoke (Occasion rule). Cloudflare, seed n/a. It
was generated deliberately as a matched pair with the Christmas cover. The same fake-signature
crop was applied.

**Tweaks:** add "Alice's Restaurant" after the kids are in bed. If the drive runs long, the
kitchen block can take more food songs: "Savoy Truffle" or "Blueberry Hill."

---

## 🤖 Between the Hedges
**Link:** https://open.spotify.com/playlist/1GSh1kZcg9msGjQ5o8eIL8
**Built:** 2026-11-14 · **Recipe:** 13 — Occasion + 17 — Sound of a place + 9 — Energy arc · **31 tracks · ~1h55m**

**Why:** a Saturday hype mix for UGA games. Instead of the generic stadium-anthem pile
("Seven Nation Army," "Sandstorm," which belong to every school), every artist is
**from Georgia**: Athens, Macon, Augusta, Atlanta. The library already leans that way:
**OutKast, Big Boi, André 3000 and Childish Gambino** are long-term top artists, and
**Drive-By Truckers** (Athens) bridge the Americana side. The UGA Redcoat Band bookends it.

**Structure (a climb to kickoff):**
- **Tailgate warm-up:** Redcoat "Pregame Fanfare," "The Devil Went Down to Georgia," Georgia
  Satellites, Black Crowes, Allmans' "Statesboro Blues," DBT's "Let There Be Rock."
- **Athens & the old guard:** R.E.M., the B-52's "Love Shack," Little Richard (Macon), James
  Brown (Augusta).
- **Small-town country:** Zac Brown Band, Luke Bryan, Jason Aldean.
- **Bridge:** Redcoat "Bulldog March Medley," then the turn to Atlanta.
- **Atlanta climb:** "Hey Ya!," "The Way You Move," Kris Kross, Soulja Boy, Ciara, "Yeah!,"
  "Welcome to Atlanta," T.I., Gnarls Barkley, "Bonfire," Migos, Future.
- **Kickoff:** "B.O.B.," Luda's "Stand Up," "Get Low," "Turn Down for What," then Redcoat's
  "Glory" to close.

**Notes:** 30/30 candidates verified. "Battle Hymn of the Bulldog Nation" and "Glory Glory"
both matched the same 42-second "Glory" cut, so the band tracks were picked from the
official *Gameday Faves: Georgia Bulldogs Classics* album instead. Several tracks are explicit
(Migos, Future, Gambino, Lil Jon). **Cover:** a privet hedge running along the sideline into a
red-and-black crowd at golden hour (the Occasion rule). The first try was photoreal with
garbled scoreboard text, so the second prompt dropped signs and moved in close.
**Tweaks:** a clean edit for kids (swap Migos/Future/"Bonfire"/"Get Low" for Ying Yang
Twins' clean edits or more Redcoat cuts), or add Munson radio calls if they turn up.

---

## 🤖 Class of 1971
**Link:** https://open.spotify.com/playlist/2iMXyNwURZrmzgfvIGVgw7
**Built:** 2026-11-06 · **Recipe:** 24 — Class of 19XX (first run of the recipe) · **28 tracks · all released 1971**

**Why 1971:** the user left the year to me. 1971 has a case as the strongest single year of
the album era, and it is strong in nearly every lane this library lives in. Country and
songwriter records: John Prine's debut, *Coat of Many Colors* (a `near_miss` on the Paste
canon tier: lots of Dolly plays, none of that album), Kristofferson, Townes. Soul: *What's
Going On*, *There's a Riot Goin' On*, *Shaft*, *Just As I Am*. Roots rock: *At Fillmore East*
(the root of the Gov't Mule lane), *Sticky Fingers*, *Cahoots*. Even the hip-hop cluster gets
a real ancestor, because Gil Scott-Heron and the Last Poets were cutting spoken word over
drums that year. Keith Jarrett and Taj Mahal, both long-term top artists, had 1971 records too.

**Structure (grouped by lane, per the recipe):**
- **Nashville & the songwriters:** "Angel from Montgomery," "Loving Her Was Easier,"
  "Coat of Many Colors," Loretta & Conway's "After the Fire Is Gone," "Man in Black,"
  Townes's "Rake." *1971 was when the songwriter took over country from the session system.*
- **Roots rock:** Little Feat's first "Willin'," "Life Is a Carnival" (Toussaint horns), Taj
  Mahal, "Dead Flowers," "Statesboro Blues" live at the Fillmore, "Going to California."
  *Rock's turn back toward the South and country after the late-60s psychedelia.*
- **The confessional turn:** "A Case of You" (Plant wrote "Going to California" about Joni,
  hence the seam), "It's Too Late," "Famous Blue Raincoat," Rodriguez's "Cause," "Life on Mars?"
  *Blue and Tapestry made the singer-songwriter album the commercial center.*
- **Soul gets political:** "Ain't No Sunshine," "Tired of Being Alone," Stevie's "If You
  Really Love Me" (his first self-produced album), "Inner City Blues," "Family Affair,"
  "Theme from Shaft." *Motown's auteurs broke the factory model.*
- **Before rap:** "The Revolution Will Not Be Televised," the Last Poets' "This Is Madness."
  *The spoken-word-over-drums template, seven years before "Rapper's Delight."*
- **Cosmic:** Keith Jarrett's "The Mourning of a Star," Alice Coltrane's "Journey in
  Satchidananda," and Funkadelic's ten-minute "Maggot Brain" to close.
  *Spiritual jazz, and funk with the guitar solo as prayer.*

**Verify:** 28/28 resolved. Five came back on the wrong *release*, and each was re-searched by
album: "Willin'" matched the 1972 *Sailin' Shoes* re-cut (swapped for the 1971 debut original),
"Life Is a Carnival" matched the *Last Waltz* live take (swapped to *Cahoots*), "Man in Black"
and "The Mourning of a Star" matched compilations (swapped to the 1971 albums). "After the Fire
Is Gone" is a 1987 compilation master of the 1971 single, kept. All 28 are original 1971
releases. Ledger: 20 new (Prine and Joni weren't in the known set, surprisingly), 8 skipped as known.

**Cover:** a lone sun-faded camper van by an empty two-lane highway at the last moment of a
summer dusk, with wires overhead. The Recipe 24 composition (new rule) is one frozen instant.
Seed 1971. It came back more photoreal than painterly, and the Pollinations watermark and a
garbled caption were cropped off (`covers/class_of_1971.jpg`).

**Possible tweaks:** a second-disc "Class of 1971, Vol. 2" (Who's Next, *Pearl*, *Nilsson
Schmilsson*, Cat Stevens, Merle, Bob Marley's early singles); or run Recipe 24 again on 1994
for the hip-hop/alt-country year (Illmatic, Southernplayalistic, *Grace*, *American Recordings*).

---

## 🤖 Talking Back — answer songs & feuds
**Link:** https://open.spotify.com/playlist/1I9j1LfAZFFqhxBs09xfiE
**Built:** 2026-11-06 · **Recipe:** 23 — Answer songs & feuds (first run of the recipe) · **24 tracks · 10 dialogues · 1952→2024** · explicit

**Why these:** Recipe 23 was the unused recipe that best fit "fun and interesting." Every pair
is an argument you can hear both sides of, and the answer record is a tradition shared by
both halves of this library: country's 1950s answer songs and hip-hop's diss tracks are the
same form. The anchors are the user's own top artists. Eminem (#2 all-time) gets his own
volley, Kendrick gets the whole 2024 war, Dolly gets answered from the other woman's side,
and Drive-By Truckers (Isbell's old band) gets the last word on the Skynyrd–Young feud.

**The dialogues (in statement → answer order, chronological by first shot):**
1. **Hank Thompson "The Wild Side of Life" → Kitty Wells "It Wasn't God Who Made Honky Tonk
   Angels"** (1952). He blames the woman; she blames the men. It's the same melody, and it
   made her the first female country star with a #1.
2. **Hank Ballard "Work with Me Annie" → Etta James "The Wallflower (Roll with Me Henry)"**
   (1954–55). A whole "Annie" series of answers; Etta's reply, cut at seventeen, is the one
   that lasted.
3. **Neil Young "Southern Man" → Lynyrd Skynyrd "Sweet Home Alabama" → Drive-By Truckers
   "Ronnie and Neil"** (1970/74/2001). Young indicts the South; Skynyrd names him in the lyric;
   thirty years later Patterson Hood explains that the two were friends and fans of each other.
4. **Dolly Parton "Jolene" → Cam "Diane"** (1973/2017). Cam wrote it as the reverse view: the
   other woman confessing to the wife.
5. **UTFO "Roxanne, Roxanne" → Roxanne Shanté "Roxanne's Revenge"** (1984). A 14-year-old
   from Queensbridge answered over the instrumental and started the Roxanne Wars, which grew
   to dozens of records.
6. **The Notorious B.I.G. "Who Shot Ya?" → 2Pac "Hit 'Em Up"** (1995/96). Pac heard the first
   as a taunt about his shooting; the reply is the most notorious diss on record.
7. **JAY-Z "Takeover" → Nas "Ether"** (2001). Jay goes after Nas on *The Blueprint*; Nas's
   answer on *Stillmatic* is generally scored the win.
8. **Eminem "Not Alike" → MGK "Rap Devil" → Eminem "Killshot"** (2018). Em fires on *Kamikaze*,
   MGK answers within a week, and Em closes it eleven days later.
9. **The 2024 volley, in release order:** Future/Metro/Kendrick "Like That" → Drake "Push Ups"
   → Kendrick "euphoria" → Drake "Family Matters" → Kendrick "meet the grahams" (about twenty
   minutes later) → "Not Like Us." Drake's "Taylor Made Freestyle" and Kendrick's "6:16 in LA"
   were never on streaming, so the chain skips them. The remaining six still read as one argument.

**Verify:** 24/24 resolved. Two came from greatest-hits comps and were re-searched: "Sweet Home
Alabama" swapped to *Second Helping*, and Etta's "Wallflower" swapped off the *Back to the
Future* soundtrack (which also credited Richard Berry) to the Modern single version. Ledger: 12 new, 12 skipped as known.

**Cover:** two old radio towers on opposite hilltops facing each other across a dark valley,
with arcs of amber signal crossing between them (the new Recipe 23 rule: call and response,
mirrored). The generator took "mirrored" literally and returned an exact left/right mirror
image, which suits the concept. Pollinations 402'd, so this was the **first cover from the new
Cloudflare Workers AI backend**; seed n/a (cloudflare), `covers/talking_back.jpg`.

**Possible tweaks:** more roots rounds (Loretta's answer records, the "He'll Have to Go" →
"He'll Have to Stay" pair), a Common vs. Ice Cube round, or a clean edit without the 1996 and
2024 rounds for family play.

---

## 🤖 Paris, du matin au soir
**Link:** https://open.spotify.com/playlist/5q52DPpAWt16SUcLQcvTui
**Built:** 2026-10-12 · **Recipe:** 13 — Occasion + 9 — Energy arc + 17 — Sound of a place + 34 — Other tongues · **61 tracks · 3h59m · 1930s→2020s**

**The brief:** a Paris playlist for the upcoming trip. It has to cover long hours on the plane
plus hotel time, and it'll play on a speaker for two, not just in headphones. Some French is
required, but it doesn't all have to be French.

**Why these recipes.** It's an occasion (13), so it has to work as background for two
listeners, and nothing is flagged explicit. A plane means a long listen, so Recipe 9 shapes
it as **one day in Paris** that runs start to finish. Recipe 17 keeps it tied to the city:
Paris songs, Paris artists, records made in Paris. Recipe 34 supplies the chanson core, but
it's used as a thread, not the whole set. This is deliberately *not* the August banlieue
rap set (*De l'autre côté du périph*), which argued against the postcard. This one is the
city you hear walking around it.

**Taste rationale.** Bridges into the library: **Daft Punk, Justice, Stardust, Phoenix, MC
Solaar** (all already played), **Miles Davis**' *Ascenseur pour l'échafaud* score
(recorded in Paris in 1957), **Dexter Gordon's *Our Man in Paris***, and Taylor Swift's
"Paris" for the shared-speaker listening. Ten picks are already-known artists, so 50 were
logged as new.

**Structure — a day:**
- **Paris wakes:** Dutronc's "Il est cinq heures, Paris s'éveille," Bechet's "Si tu vois ma
  mère" (the *Midnight in Paris* opener), Hardy, Django's "Minor Swing," Paris Combo,
  Josephine Baker, Thomas Dutronc's "J'aime plus Paris."
- **Walking the city:** Joe Dassin's "Champs-Élysées," Gainsbourg's "Le poinçonneur des
  Lilas" (the metro ticket-puncher), Ratatouille's "Le Festin," Amélie, France Gall, Zaz,
  Négresses Vertes, Manu Chao, Amadou & Mariam, Grace Potter's "Paris (Ooh La La)," Yael
  Naim, then the modern stretch: Phoenix, Taylor, Polo & Pan, L'Impératrice, MC Solaar,
  Christine and the Queens, Clara Luciani, Angèle, Vianney, Stromae, Indila, and Tellier's
  long "La ritournelle."
- **Golden hour:** Ella's "I Love Paris," Sinatra's "April in Paris," Piaf's "La vie en
  rose," Aznavour's Montmartre "La bohème," Montand, Brel, Gainsbourg & Bardot, Trenet,
  Legrand, "Nuages," Dexter Gordon, Bud Powell's "Parisian Thoroughfare," Gotan Project,
  Biolay, and "Non, je ne regrette rien."
- **Night out:** Juliette Armanet's "Le dernier jour du disco," St Germain's "Rose rouge,"
  Caravan Palace's electro-swing, then French touch: "Digital Love," "Music Sounds Better
  With You," Cassius, "D.A.N.C.E.," Breakbot, and "Something About Us" to cool it down.
- **Back at the hotel:** Air ("La femme d'argent," "Playground Love"), Gainsbourg & Birkin's
  "Je t'aime… moi non plus" (added after the build, once explicit content was OK'd), Miles's "Générique,"
  Satie's Gymnopédie, "Clair de lune," and Tiersen's "Comptine" to end.

**Verify:** 63 candidates, all resolved. Two drifted: Kenny Clarke's "Paris" came back as a
Miles/Coltrane 1960 Olympia bootleg (cut), and St Germain's "Rose rouge" came back as a
10-minute Ron Trent remix (swapped for the *Tourist* original). Peyroux's "La vie en rose"
was cut so the song appears only once.

**Cover:** zinc mansard rooftops and chimney pots, with the sky going from pink dawn to
violet dusk (the energy-arc composition). City name and landmark nouns were left out per
the attractor rule, and no tower appeared. Seed 2611; the Pollinations watermark was
cropped off (`covers/paris_day.jpg`).

**Possible tweaks:** more current French pop (Pomme, Feu! Chatterton, Ibrahim Maalouf) if
the speaker sessions want it; trim the chanson block if golden hour runs long.

---

## 🤖 Haunted House Chores
**Link:** https://open.spotify.com/playlist/5qsLBl7lT2oQrcDIqdxeUb
**Built:** 2026-10-04 · **Recipe:** 13 — Occasion + 16 — Thematic thread + 9 — Energy arc · **37 tracks · 1700s→2025** (revised spookier same day)

**The brief:** a family-friendly Halloween playlist to play around the house while everyone
does chores. That means three filters: songs about Halloween, nothing truly scary or
lyrically rough, and music that works in the background.

**Why these recipes.** It's an occasion (13), but the subject (ghosts, witches, monsters,
skeletons) holds it together the way Recipe 16 asks for, so every track has to *audibly*
be Halloween. That rules out "spooky-sounding" songs that aren't about anything spooky.
Recipe 9 does the sequencing so the energy rises and falls instead of staying flat.

**Taste rationale.** Spotify's editorial Halloween sets are dead to this app, so this is
bent through the library. **Stevie's "Superstition," Satchmo, and Hugh Laurie's "St James
Infirmary"** (played three times in a row in the latest dump) are owned anchors. Johnny Cash
and CCR stand in for the Americana cluster, and the hip-hop cluster gets the only two
kid-safe Halloween rap records: Fresh Prince's "A Nightmare on My Street" and Run-DMC's
"Ghostbusters." **KPop Demon Hunters** is the kid bridge: the Saja Boys *are* demons, so
"Your Idol" is a legitimate Halloween song, and "Golden" was already a household favorite.

**Spookier revision (same day).** The first cut leaned on novelty: "Purple People Eater,"
"Witch Doctor," "Love Potion No. 9," "Haunted House," "Zombie Jamboree," "Bruno," "Golden,"
Run-DMC's duplicate "Ghostbusters," and Grieg all came out. The replacements are eerie but
still kid-safe: atmosphere (theremin, pipe organ, film scores) instead of gore. Edited in
place, so the link didn't change.

**Structure.**
- **Dusk (1–3):** the Twilight Zone theme → Herrmann's theremin from *The Day the Earth
  Stood Still* → Bach's Toccata and Fugue in D minor, the haunted-house organ.
- **Lamplighting (4–8):** Addams Family theme → Satchmo's skeletons → Screamin' Jay → "Spooky"
  → Hugh Laurie's "St James Infirmary."
- **The old weird (9–15):** Ralph Stanley's a cappella "O Death" → the Handsome Family's "Far
  From Any Road" → "Ghost Riders in the Sky" → "Season of the Witch" → Kate Bush's
  "Wuthering Heights" (sung by a ghost at the window) → "People Are Strange" → Tom Waits'
  "What's He Building?", the creepiest track here, with no bad words, just a neighbour you
  start to wonder about.
- **Grown-up groove (16–22):** "Paint It, Black," "Superstition," "Bad Moon Rising,"
  "Werewolves of London," "Goo Goo Muck," "Somebody's Watching Me," "A Nightmare on My
  Street."
- **Kid zone (23–29):** John Carpenter's *Halloween* theme as the pivot → "Grim Grinning
  Ghosts" → *Beetlejuice* main titles → "This Is Halloween" → "The Witches Are Back" → "Your
  Idol" → "Spooky Scary Skeletons."
- **Party peak (30–34):** "Dead Man's Party" → "Ghostbusters" → "Thriller" → "Time Warp" →
  "Monster Mash."
- **Lights out (35–37):** "Night on Bald Mountain" (the *Fantasia* nightmare) → "Danse
  Macabre" → the *Exorcist* bells from "Tubular Bells," ending cold.

**Verification.** 34 candidates; all resolved, but four matched the wrong version. Bette
Midler's Hocus Pocus "I Put a Spell on You" isn't on Spotify (licensing filtered it, and
only karaoke versions came back), so Hocus Pocus 2's "The Witches Are Back" took its place.
"Spooky Scary Skeletons" resolved to the Undead Tombstone Remix, which is the viral version
kids actually know, so it was kept. Nina Simone's "Spell" was cut as the third version of
the same song. The `--new-only` flag skipped 4 known artists; 29 records were logged, plus 12 from the revision.

**Lyric check.** "What's He Building?" is the scariest *feeling* track for small kids,
though it has no bad words. "Werewolves of London" ("mutilated late last night") and "St James
Infirmary" (a lost love) are the two edgiest picks. Both are standard Halloween fare, but
they're the first to cut for very young ears.

**Cover:** not set. Seed 1031 came back photoreal and gloomy, drew two moons and carried
the Pollinations watermark, so it was rejected. The retry (seed 2025: three friendly
jack-o'-lanterns on porch steps, pumpkin orange / plum / candle gold) got a 402, the same
block that left the bagpipe cover unset.

**Tweaks:** for an even darker evening edit, add Dr. John's "I Walk on Gilded Splinters,"
Bauhaus's "Bela Lugosi's Dead," or Siouxsie's "Spellbound." The novelty tracks cut in the
revision are a ready-made lighter daytime version. Or add the rest of the
KPop Demon Hunters soundtrack ("Takedown," "Soda Pop") for a kid-heavier version.

---

## 🤖 Nothing Original — Athenry to the Dub Side
**Link:** https://open.spotify.com/playlist/1F2CMnAgibJlHLX6PDpWbw
**Built:** 2026-09-29 · **Recipe:** 8 — Multi-node morph, with a covers-only constraint · **32 tracks** (extended from 24 the same day)

**The brief:** a four-node morph where **every track is a cover**: Dropkick Murphys' "Fields
of Athenry" → Sturgill Simpson's "In Bloom" (his Nirvana cover) → a great rap cover → a
track from Easy Star All-Stars' *Dub Side of the Moon*. The covers-only rule changes how the
chain is built. Each stepping stone has to be close to its neighbours in sound, and also has
to be a cover. The segues also get a second layer: most transitions are a genre crossing
over into another genre's songbook.

**Structure (the trail):**
- **Athenry → In Bloom (1–11), Irish pub to grunge-country.** Dropkick Murphys → The Pogues'
  "Dirty Old Town" (Ewan MacColl) → the Pogues again on Eric Bogle's "And the Band Played
  Waltzing Matilda" → Social Distortion's "Ring of Fire" (punks playing Cash)
  → Charley Crockett's "Jamestown Ferry" (Tanya Tucker) → Old Crow Medicine Show's live "Visions
  of Johanna" (from their full-album *Blonde on Blonde* tribute) → Stapleton's "Tennessee Whiskey"
  → Molly Tuttle's "She's a Rainbow" (the Rolling Stones, done bluegrass) → Punch Brothers' "Kid A" (bluegrass playing Radiohead) → Johnny Cash's "Rusty Cage"
  (Cash playing Soundgarden) → **Sturgill, "In Bloom."** The Cash cover lands right before
  Sturgill because it makes exactly the same move: a country singer taking a Seattle grunge
  song.
- **In Bloom → Walk This Way (12–20), rock to soul to rap.** Hendrix's "All Along the
  Watchtower" (Dylan) → Otis Redding's "Satisfaction" (the Stones, played as soul) → Joe Cocker's "With a Little Help" (Beatles) → Aretha's "Respect"
  (Otis again, now the one being covered) → Ike & Tina's "Proud Mary" (CCR) → Al Green's "How Can You Mend a Broken Heart" (Bee Gees) → Gnarls Barkley's "Gone
  Daddy Gone" (Violent Femmes, with Willie Dixon folded in) → **Run-DMC's "Walk This Way,"**
  the rap node. It's the most famous rap cover there is, and a rock song, so it's also a
  hinge. Snoop's "Lodi Dodi" (Slick Rick) follows as rap covering rap.
- **Rap → Dub Side (21–32), rap to reggae to dub.** The Fugees are the bridge: "Killing Me
  Softly," then their Bob Marley cover "No Woman, No Cry." Then Desmond Dekker singing Jimmy
  Cliff's "You Can Get It," Jimmy Cliff singing Johnny Nash's "I Can See Clearly Now" (two
  men covering each other's circle), Ken Boothe's "Everything I Own" (Bread, turned into a UK #1
  lovers-rock record), Toots doing **"Country Roads"** (a callback to the
  country stretch), Peter Tosh's "Johnny B. Goode" (Chuck Berry), The Specials' "A Message to You Rudy" (Dandy Livingstone; 2 Tone ska), UB40's "Red Red Wine" (Neil Diamond), and Sublime's "Scarlet Begonias"
  (Grateful Dead). The last two are Easy Star All-Stars: "Karma Police" from *Radiodread*,
  a deliberate echo of the Punch Brothers' Radiohead cover in segment 1, and then **"Money"**
  from *Dub Side of the Moon* to close.

**Verify notes:** all 28 candidates resolved to the intended recording, with zero misses. That
makes sense, since these are mostly famous studio covers on their original albums. Two
matches came from compilations, not the original albums: Aretha's "Respect" (*Atlantic
60th*) and Toots' "Country Roads" (a *Millennium Collection*). The recordings are the right
ones. Gnarls Barkley's track is the St. Elsewhere medley with "I Just Want to Make Love to
You." Four verified picks were held back: Cash's "Hurt" (Cash already has a seat) and three
more Dub Side tracks ("Speak to Me / Breathe," "Time," "Eclipse"). `--new-only` skipped
Crockett, Sturgill and Easy Star as already known and logged 20. **Extension:** six more
covers, two per segment, all verified to the right recordings. Molly Tuttle and Otis Redding
were skipped as already known, and 4 more were logged. The two reserves, Old Crow's "Visions
of Johanna" and Peter Tosh's "Johnny B. Goode," were then added too (32 total). Old Crow was
skipped as already known.

**Possible tweaks:** swap "Money" for "Eclipse" to end on the album's actual finale.
"Hurt" can take Rusty Cage's slot for a darker lead-in to Sturgill.

**Cover:** a moonlit, rain-wet harbour town, lamps reflected in the water. The prompt asked
for a left-to-right panorama (Recipe 8's rule) from an Irish harbour to a Jamaican beach, and
the generator gave one scene instead. It still works: the "Dirty Old Town" start sits under
the Dub Side moon. It drifted photoreal, as usual. Seed 5150; watermark cropped.

---

## 🤖 A Long Way to the Top — Bagpipes Go Everywhere
**Link:** https://open.spotify.com/playlist/3ghk4pepvMYuNcrnR1nyN3
**Built:** 2026-09-29 · **Recipe:** 30 — Instrument portrait (second run; the first was the horn) · **18 tracks**

**Why these:** the ask was a *fun* bagpipe playlist. That points at the risk Recipe 30 warns
about, the museum tour. The bagpipe's story is good because its reputation is so narrow.
People think of funerals and tartan, but the same instrument is a Balkan dance machine, a
jazz horn, a hard-rock hook and a nu-metal intro. So I followed the lineage but put the
weight on the crossover stations, where the pipes show up somewhere nobody expects them.
The one bridge to your own music is **Davy Spillane's "Atlantic Bridge,"** where uilleann
pipes trade lines with **Béla Fleck** and **Jerry Douglas**.

**Structure (lineage order: what the pipes are doing at each station):**
- **Ceremony (1):** Royal Scots Dragoon Guards, "Amazing Grace." Great Highland pipes in
  their best-known form: one melody over a fixed drone. It was a real UK #1 in 1972.
- **The older, wider family (2–3):** Kostadin Varimezov, "Vodeno horo" (Bulgarian **gaida**,
  playing fast ornamented dance rhythm rather than stately melody), and Susana Seivane's
  Galician **gaita** muiñeiras.
- **Ireland: pipes that play chords (4–6):** The Chieftains' "The Foxhunt." Paddy Moloney's
  **uilleann** pipes, which are bellows-blown and have regulators that add chords, act out a
  whole hunt with hounds and horn calls. Then The Bothy Band's reel set, then the Spillane,
  Fleck and Douglas track, the point where the pipes reach Nashville.
- **Jazz (7):** Rufus Harley, "Bagpipe Blues" (1965). Harley played Highland pipes as a
  post-bop horn, with the drone working like a pedal point under modal blues.
- **Pop and rock (8–10):** Wings' "Mull of Kintyre" (Campbeltown Pipe Band), AC/DC's "It's a
  Long Way to the Top" (Bon Scott on pipes, trading riffs with the guitars), and **Big
  Country's "In a Big Country," the joke station**: those "bagpipes" are Stuart Adamson's
  guitars, played through effects to sound like pipes.
- **Punk and metal (11–14):** Dropkick Murphys, The Real McKenzies, Korn's "Shoots and
  Ladders" (Jonathan Davis plays the pipe intro), and Eluveitie's "Inis Mona." Here the pipes
  play the riff over distortion. Inis Mona reuses the Breton tune "Tri Martolod."
- **Electric pipes (15–17):** Hevia's "Busindre Reel," an Asturian gaita through a MIDI
  controller that became a European pop hit; Peatbog Faeries' Celtic dance music; and the
  Red Hot Chilli Pipers' live Smoke on the Water / Thunderstruck set, pipes as a stadium band.
- **Modern return to the drone (18):** Brìghde Chaimbeul on Scottish smallpipes. Almost
  minimalist, all drone and texture, ending where station 1 began.

**Verify notes:** 26 candidates, 8 cut. Three were misses that came back as a different real
track: Paddy Keenan's "The Long Note" returned **De La Soul's "Breakadawn,"** Carlos Núñez's
"Mambo de la Gaita" returned a Venezuelan llanero track, and Breabach returned an unrelated
band called Wreath. Three tracks verified but were cut on instrument grounds, per Recipe 30's
guardrail: Alan Stivell's "Tri Martolod" (Celtic harp, not pipes, though its tune survives in
the Eluveitie track), The Waterboys' "Fisherman's Blues" (fiddle), and Mànran's "Latha Math"
(the band has a piper, but I couldn't confirm he's on that track). The other two cuts were a
Peatbog Faeries duplicate and a Brìghde Chaimbeul title mismatch, which I kept at artist level
because she is a solo smallpipes player. **Dropkick Murphys is the one pick that rests on
memory:** the main riff is mandolin, and the pipes come in on the chorus. Swap it out if the
pipes turn out to be buried. `--new-only` logged all 18 as new.

**Possible tweaks:** add a Galician station anchored by **Carlos Núñez** (he's on Spotify;
the title just missed). For a Breton station, add a bagad (a Breton pipe-and-bombarde band).
For a party edit, drop stations 2–3 and 18 and lead with AC/DC.

**Cover:** not set yet. The first generation (seed 4412) put a piper figure in the frame with
a garbled face, which the style guide rules out. Seed 7731 read "bagpipes... tartan bag" literally and painted two purple backpacks on a moor, so avoid the word "bag" and describe the drones and chanter instead. Beyond those two, Pollinations returned **402
Payment Required** on every retry. Planned prompt: one set of pipes alone on a mossy rock,
empty glen fading to amber, heather purple and moss green (Recipe 30 composition rule).

---

## 🤖 Pumpkin Park Party
**Link:** https://open.spotify.com/playlist/14HjSIh4WLZkzFTqMQjEaa
**Built:** 2026-09-25 · **Recipe:** 13 — Occasion + 9 — Energy arc · **35 tracks · 2h00m**

**The brief:** a 2-hour sixth-birthday party in a park, outdoors. The kids are mostly on the
playground, with a pumpkin-painting table. Stated taste: she's into **KPop Demon Hunters** and
**pop stars**. The mix should be kid-first but tolerable for parents, with a light fall touch
at the pumpkin table and nothing spooky.

**Taste rationale.** The household layer in `config/household_artists.txt` (Frozen, Moana,
Bluey) was the starting guess, but she has moved on. Movie soundtracks weren't selected, so
KPop Demon Hunters is the one soundtrack in the mix: six tracks, including TWICE's "Strategy"
from the same film. "Pink Pony Club" (113 plays this year, the top track in the 2026
history) and "Hot To Go!" gave Chappell Roan two seats. The adult-facing picks overlap
deliberately with "Windows Down, Everybody Sings" (Hey Ya!, September, Linus and Lucy,
Lovely Day). For a singalong crowd, songs everyone already knows are the goal.

**Structure.**
- **Arrival (1–6):** Happy → ABC → Shake It Off → Can't Stop the Feeling → Walking on
  Sunshine → Hot To Go!
- **Playground peak (7–15):** How It's Done, Dynamite, APT., Soda Pop, Espresso, Levitating,
  Hey Ya!, Try Everything, Good Time.
- **Pumpkin table (16–24):** September → Linus and Lucy → Better When I'm Dancin' (from the
  Peanuts movie) → Lovely Day → Great Pumpkin Waltz → Harvest Moon, the only slow song, for
  the painting lull → I'm a Believer → What It Sounds Like → Love Story.
- **Second wind (25–32):** Pink Pony Club, Strategy, Dance the Night, Firework, Wannabe, Shut
  Up and Dance, The Fate of Ophelia, Call Me Maybe.
- **Finale (33–35):** **Golden** at the climax, then Celebration, then Here Comes the Sun to
  send everyone home.

**Verify notes.** 35/35 resolved. Three first matches picked the wrong version and were
re-pinned. Levitating came back as the DaBaby feature (swapped for the album solo cut),
Walking on Sunshine as the 2004 re-recording, and I'm a Believer as a 2006 alternate mix.
Nothing was logged to the discovery ledger because this is an occasion set, not a discovery
set. Borderline lyrics that were kept: Espresso (mild innuendo) and APT. (a drinking-game
title that goes over kids' heads). Uptown Funk was left out over "hot damn."

**Possible tweaks.** Move Golden to cake time if the cake lands before the end. Harvest Moon
is the easiest cut if the energy dips. Swap in "Takedown" or "Your Idol" if she wants more
KPDH (Your Idol is the villain song, so it's a bit dark).

**Cover:** a close-up of a pink pumpkin on fallen gold maple leaves, with a teal pumpkin
behind it. Seed 1206, with the prompt starting "close-up of a bright pink pumpkin covered in
sky blue and gold polka dots, one short curved green stem, filling the frame…". The first
cover (seed 2419, pumpkins fused together) was replaced after the user spotted a double stem.
Lessons for this generator: multiple pumpkins fuse, stack, or turn into jack-o'-lanterns;
"painted" placed late in the prompt is ignored (the pumpkins come back plain orange); and a
named table takes over the frame. Lead with the colors, ask for a close-up of a single
subject, and drop the furniture. Pollinations ignores `nologo` on the free tier, so the
watermark is cropped off (top 91.5% center square, upscaled to 1024).

---

## 🤖 The Engine — wordless work  ·  🤖 The Sprint — wordless push
**Links:** https://open.spotify.com/playlist/7foHTARZxaOxbIyJUQfh34 · https://open.spotify.com/playlist/5UPGXAwLzXRrgwMcmuyamu
**Built:** 2026-09-21 · **Recipe:** 33 — Wordless ∪ 34 — Other tongues, sequenced with 9 — Energy arc · **27 tracks · 1h54m** and **19 tracks · 1h27m**

**The brief:** focus music for work. Two stated constraints — *no English lyrics* (they pull
attention), and *high BPM* ("I tend to work at the pace of the music"). Everything else open.

**Why this recipe pair.** The constraint is "no English lyric," and there are exactly two ways
to satisfy it: remove the lyric (Recipe 33) or change its language (Recipe 34). Neither alone
covers the brief — 33's instrumental canon skews slow and textural, 34's singer-songwriter
canon skews slower still — so this is their **union**, filtered by tempo, then finished by 9.
Running them as a union rather than picking one is the only reason there's enough high-tempo
material to fill two hours twice.

**The reframe that did the work.** "High BPM" and "focus" are in tension, and taking the BPM
request literally would have produced a bad playlist. Fast music that is also *eventful* —
key changes, dynamic drops, a hook that resolves — hijacks attention harder than lyrics do.
The variable that actually matters is **hypnotic repetition at tempo**: a groove that never
resolves, so there is nothing for the ear to track. Tuareg assouf, Ethio-jazz, instrumental
Afro-funk, Turkish psych and Japanese math rock are all built that way. Tempo was kept as the
floor (no ballads anywhere) and repetition became the actual selection criterion.

**The library already pointed here.** `recently_played` in the newest taste dump is almost a
brief for this playlist on its own — Mdou Moctar, Innov Gnawa, Mulatu Astatke, The HU,
Huun-Huur-Tu, Wardruna, Mariya Takeuchi, all in one recent run. This isn't a cold reach; it's
the formalization of a lane already being circled. Two prior playlists were checked and
avoided: the Paris banlieue set (2026-08-29) already owns non-English rap, and the blues/gospel
river (2026-08-25) owns the roots lane.

**Splitting into two, and why by function rather than genre.** The user said "playlists,"
plural. The obvious split is instrumental vs. non-English-vocal, which is an *analyst's* split
— it reflects how the set was built, not how it gets used. The useful split is by **what the
work needs**: a default two-hour cruising set, and a faster gear for pushing. So The Engine is
a sustained hypnotic plateau and The Sprint is harder and shorter, and each is a coherent
listen rather than half of one.

**Structure — The Engine (27):**
- **Settle (1–3):** Khruangbin "Maria También," Hailu Mergia "Lala Belu," Menahan Street Band
  "Make the Road by Walking." Grooving but unhurried — the on-ramp.
- **Build (4–8):** Akalé Wubé, Gétatchèw Mèkurya, El Michels Affair, Surprise Chef, Los Mirlos'
  "Sonido Amazónico." Ethio-jazz and instrumental funk, tempo climbing.
- **The plateau (9–15) — the point of the whole playlist.** Seven straight of Tuareg assouf:
  Tinariwen, Imarhan, Bombino, Tamikrest, Songhoy Blues, Mdou Moctar, Etran de L'Aïr. Tamasheq
  and Songhay lyrics, circular guitar figures, no resolution for forty minutes. This is the
  block that carries an actual work session.
- **Peak (16–20):** the Turkish psych run — Altın Gün "Goca Dünya," Erkin Koray "Cemalim,"
  Barış Manço "Alla Beyim," Selda Bağcan "İnce İnce Bir Kar Yağar," Altın Gün again. Highest
  energy in the set and still entirely repetition-driven.
- **Sustain and land (21–27):** Antibalas, Bixiga 70, Polyrhythmics, Ikebe Shakedown, The
  Shaolin Afronauts, Orgone — long-form instrumental Afrobeat that keeps the pace without
  peaking again — closing on Kikagaku Moyo's "Dripping Sun," the one track allowed to drift.

**Structure — The Sprint (19):** opens acoustic-fast on Rodrigo y Gabriela's "Tamacun," through
an instrumental math-rock run (CHON, LITE, Covet, toe, tricot, Polyphia) into heavy
(Boris "Pink," Kel Assouf "Ténéré," Bab L' Bluz, Gaye Su Akyol), then Mongolian folk metal
(The HU, Nine Treasures, Tengger Cavalry), and finishes on a Balkan brass acceleration —
Taraf de Haïdouks "Turceasca," Fanfare Ciocărlia "Asfalt Tango," Goran Bregović "Kalashnikov,"
"Iag Bari." The closing four get genuinely faster track over track; it ends at a run.

**Tweaks and deliberate cuts.** 50/50 verified, zero misses — unusual, and probably because
these are catalogue artists with stable single-album releases rather than the compilation
thickets that broke the Paris and Joshua Tree runs. Four candidates were cut after verifying
clean, all on fitness rather than availability: **Gojira "Flying Whales"** is a French band
singing in English and simply fails the constraint — the reminder that "foreign band" and
"non-English" are different tests; **Mono "Ashes in the Snow"** (12-minute slow build, wrong
job); **Acid Mothers Temple "Pink Lady Lemonade"** (20-minute drone); **Melt-Banana "The Hive"**
— fast and effectively wordless, but chaotic enough to fight focus rather than carry it,
which is the same failure mode as an English lyric by another route. `--new-only` skipped
Khruangbin, Mdou Moctar and The HU as already-known; 43 records logged. **Open question for
the user:** the Turkish peak (16–20) is the one block with prominent lead vocals, and if it
turns out that a *voice* is distracting regardless of language, that's the section to pull —
Engine survives as a 22-track instrumental set without it.

**Covers:** The Engine asked for a weaving loom with threads blurred into continuous motion
(Recipe 9's rising form, bent toward a loop) and came back as a **hypnotic amber vortex** —
better for the concept than the prompt was, and kept. Seed 7412. The Sprint is a storm front
sweeping across a plain of windblown grass, the squall line rising then breaking toward the
viewer — Recipe 9's arc read literally as weather. Seed 3308. Both first attempts, no text
artifacts. Landscape and abstract motion continue to take the impasto treatment far better
than the rooms and interiors that keep pulling photoreal.

---

## 🤖 Generator Party — Joshua Tree
**Link:** https://open.spotify.com/playlist/2d4X5RgwENm9KgHrSocByg
**Built:** 2026-09-09 · **Recipe:** 17 — Sound of a place, sequenced with 9 — Energy arc · **24 tracks · 1967→2019 · 1h57m**

**Who it's for:** built as a gift for the user's brother, heading to Joshua Tree National Park
for a weekend with friends. **This is the first playlist here not built from bgmaddox's taste
dump** — the recipient's taste is unknown, so the anchor is entirely the place. Two standing
conventions were deliberately suspended: candidates were *not* filtered against
`known_artists` or the discovery ledger (those guards exist to find things new to *this*
user, and are meaningless for someone else), and the picks were **not** written to
`data/discovery_log.jsonl`. Logging them would have marked two dozen desert-rock artists as
"already surfaced to the user" and suppressed them from his own future discovery runs —
a silent corruption of the ledger's meaning.

**Why this recipe:** the ask was "psychedelic-ish California desert," which sounds like a
*vibe* brief but is actually a **place** brief — and Joshua Tree has a real, tightly-bound
scene with a documented roster, so Recipe 17 applies literally rather than by metaphor. The
alternative reading (Recipe 13, occasion) would have produced generic "desert vibes"; this
produces the actual music of that actual sand.

**The find that made it.** `genre-find "desert rock"` misses — there is no such everynoise
genre. **`palm desert scene` is one**, and `genre-roster` returns 62 artists in centrality
order whose head is the exact canon: Queens of the Stone Age, Eagles of Death Metal, Kyuss,
Mark Lanegan, Fu Manchu, Brant Bjork, Desert Sessions, Yawning Man, Fatso Jetson. That roster
did the work session knowledge would otherwise have guessed at.

**The scene's binding thread** is what Recipe 17 asks you to name, and here it's unusually
concrete — two things, both physical:
- **The generator parties.** Before any of these bands had a label, kids from Palm Desert
  hauled gas generators into the sand outside town and played until the fuel ran out. Mario
  Lalli (Fatso Jetson) organized them; Gary Arce (Yawning Man) invented the reverb-drenched
  instrumental style there. Kyuss grew directly out of those parties, and Queens of the Stone
  Age grew out of Kyuss. The playlist opens with Arce and Lalli for that reason — the source,
  not the famous descendants.
- **Rancho de la Luna**, the studio in Joshua Tree itself, where the Desert Sessions records
  were cut. "Crawl Home" is the most literally on-location track in the set.
- Chris Goss (Masters of Reality) produced Kyuss *and* QOTSA and is the scene's connective
  tissue — he's in at #18 as the invisible author rather than as a headliner.

**Structure — the arc:**
- **Arrival (1–4):** Yawning Man's "Perpetual Oyster," Fatso Jetson's "Magma," Kyuss's
  "Gardenia," Sacri Monti. Instrumental, wide, hypnotic — sundown, before anything kicks in.
- **Ignition (5–9):** "Green Machine," Fu Manchu's "King of the Road," Nebula, Brant Bjork,
  Slo Burn (John Garcia's post-Kyuss band).
- **Peak (10–15):** "Regular John" → "Demon Cleaner" → "No One Knows" → Eagles of Death Metal
  → "Evil Eye" → Vista Chino. Six straight, windows down.
- **Rancho / the long drift (16–18):** Desert Sessions' "Crawl Home," then Earthless's
  14-minute "Uluru Rock" as the deliberate centerpiece jam — the long instrumental is a genre
  convention, not an accident, and it goes exactly where a long jam belongs, after the peak.
  Masters of Reality lands it.
- **Night drive home (19–24):** Mark Lanegan, Night Beats, Allah-Las, Love's "Alone Again Or,"
  "Riders on the Storm," and **Gram Parsons' "Return of the Grievous Angel"** as the closer —
  Parsons died in Joshua Tree in 1973, and his body was stolen and burned at Cap Rock inside
  the park. It's the single most Joshua-Tree-specific piece of music history that exists.

**Verification — three real catches, all invisible to a URI-only check.** All 30 candidates
returned URIs; `verify_detail` then killed three of them:
- **Fatso Jetson "Nine Tenths of the Law" → Tame Impala, "I Don't Really Mind."** Wrong artist,
  wrong song, real track.
- **Unida "Nervous" → Malte Marten, "Nervous System Regulation."** Browsing the catalog
  directly showed why: **Unida isn't on Spotify at all**, and the artist search resolves to
  *Saulo Duarte e a Unidade*, a Brazilian band. Cut entirely rather than substituted.
- **Osees "The Dream" → a live take** off *Levitation Sessions Vol. II*. Cut (SF garage-punk
  was off-brief for the desert anyway).
Fatso Jetson was recovered by browsing top tracks and taking "Magma" off *Toasted!* — squarely
in the Man's Ruin-era scene window. Mondo Generator's only hit was an extended-version reissue
and was dropped for the same reason.

**Deliberate exclusions:** the Last.fm desert-psych lane off Yawning Man and Earthless is
dominated by Europeans — Colour Haze (German), Causa Sui (Danish), Weedpecker (Polish),
Naxatras (Greek), Somali Yacht Club (Ukrainian). All good, none Californian, all cut. The
California psych that stayed is Earthless and Sacri Monti (both San Diego) and the LA elders.

**Cover:** high desert at dusk under a starfield, empty sand to the horizon — Recipe 17's rule
is *the place at its own eye level*, so no Joshua tree in frame and no park landmark, the same
discipline the Paris cover needed. Seed 2456; seed 7719 was rejected for faint garbled
lettering in the corner, and adding "no signature, no frame, no border" cleared it. Came back
more photoreal than impasto — the documented drift.

**Possible tweaks:** it's heavy by design. A mellower edit for the drive out drops Vista Chino,
Mondo-adjacent heaviness and Lanegan, and leans on Yawning Man, Allah-Las and Chicano Batman
(verified, held back). If he wants more: the whole 62-artist roster is available, and Spirit,
The Byrds' "Eight Miles High" and Chicano Batman's "Black Lipstick" all verified clean.

## 🤖 Windows Down, Everybody Sings
**Link:** https://open.spotify.com/playlist/26kdZSERhy1uffkdxfFmCz
**Built:** 2026-09-02 · **Recipe:** 13 — Occasion in *your* style, finished with 9 — Energy arc · **20 tracks · 1962→2021**

**Why this recipe:** "family friendly, spanning eras and genres" is an *occasion* brief, not a
discovery brief — which is exactly what Recipe 13 exists for, since Spotify's editorial
"Family Road Trip" endpoints are dead to this app. The whole point of 13 is that the occasion
gets bent through your own clusters instead of arriving generic, so this is a car full of
Motown, Americana and bluegrass rather than a car full of kids' music.

**The constraint that did the shaping.** Family-friendly is a *lyrical* filter, and it lands
hardest on the cluster you'd otherwise lean on: your hip-hop cluster is your second-biggest
(Eminem, Kendrick, Outkast, Gambino all in your long-term top 30) and almost none of it is
clean. So hip-hop gets exactly one seat — "Hey Ya!", the one radio-safe Outkast record — and
the energy it would have carried is redistributed to soul, Motown and funk instead. Two more
casualties worth naming: Rateliff's "S.O.B." and Sturgill's "Turtles All the Way Down" are
both obvious picks from your top artists and both were cut on lyrics; Rateliff kept his seat
via "Coolin' Out."

**Familiarity is the feature, not a miss.** `log-add --new-only` skipped 17 of 20 picks as
already-known artists. On a discovery playlist that would be a failure; here it's the design —
a singalong set only works if people already know the words. Only Sam Cooke, The Jackson 5 and
Paul Simon logged as new to the ledger.

**Structure — the arc (warm-up → peak → landing):**
- **Warm-up (1–4):** Bill Withers "Lovely Day," Old Crow "Wagon Wheel," Sam Cooke "Twistin'
  the Night Away," Childers "All Your'n." Warm, mid-tempo, everybody-knows-it.
- **Build (5–10):** Stevie Wonder, Jackson 5, Paul Simon "You Can Call Me Al," Vampire
  Weekend "A-Punk," "You're Welcome" from *Moana* as the deliberate kid moment, Elton John
  "Crocodile Rock."
- **Peak (11–15):** "September" → "Hey Ya!" → "Get Lucky" → Rateliff "Coolin' Out" → Billy
  Strings "Away From the Mire." Three floor-fillers back to back, then bluegrass takes the
  peak out.
- **Landing (16–20):** Lake Street Dive, Avetts "Live and Die," Vince Guaraldi "Linus and
  Lucy," Iz's "Over the Rainbow," Louis Armstrong "What a Wonderful World" as the closer.

**Era spread:** 1962, '65, '67, '69, '70, '72, '77, '78, '86, '93, 2003, '04, '08, '12, '13,
'16, '18, '19, '19, '21 — no decade from the '60s on goes unrepresented.

**Verification:** 20/20 verified, zero misses. `verify_detail` run on the eight
karaoke-collision risks (Iz, Guaraldi, Louis Armstrong, Sam Cooke, Jackson 5, Elton John,
Dwayne Johnson, Outkast) — every one resolved to the canonical original album.

**Cover:** open two-lane highway through summer fields at golden hour — Recipe 13's "single
immersive scene of the occasion" rule, the occasion being the drive itself. Seed 3312.

**Possible tweaks:** it skews American; a second pass could bend the global thread from your
recent plays (Mdou Moctar, Innov Gnawa, Mulatu Astatke, The HU) into the build section — all
instrumental-or-not-in-English, so all clean by default.

## 🤖 De l'autre côté du périph — rap from the Paris banlieue
**Link:** https://open.spotify.com/playlist/6vjnLoYYln9rLDNJPrKvdo
**Built:** 2026-08-29 · **Recipe:** 17 — Sound of a place · **19 tracks · 1994→2024**

**Why this recipe:** a trip to Paris in October. Recipe 17 is the only recipe anchored to a
*where* rather than a what or a when — and it had never been run before this. It also had no
data route until this session; step 2 used to just say "populate from session knowledge."

**The finding that set the angle.** *The Sound of Paris FR* (everynoise's Every Place at Once,
100 tracks) contains **no Piaf, no Gainsbourg, no Django, and no Daft Punk**. That is not an
omission — the playlist ranks what a city *over-indexes* on relative to every other city, and
the globally famous Paris exports don't over-index anywhere. What's left is overwhelmingly
**rap from the banlieue**: NTM's "Seine Saint-Denis Style," Lunatic, Mafia K'1 Fry, 113,
Tandem's "93 Hardcore." The postcard scenes are the ones the data argues against.

**The correction that shaped it.** The obvious framing was "the 93" — Seine-Saint-Denis, the
department NTM made famous. Checking origins in Wikidata and MusicBrainz broke that cleanly:
**the biggest names aren't 93.** Mafia K'1 Fry, 113, Rohff and Kery James are **94**
(Vitry/Orly). Booba is **92** — "92i" is literally his department code. Ärsenik and Sinik are
**95** (Sarcelles); PNL is **91** (Corbeil-Essonnes). So the scene is the whole suburban ring,
not one department, and the playlist says so.

**The thread underneath it.** Birthplaces, pulled per artist: Kery James → Les Abymes,
Guadeloupe. Rohff → Antananarivo, Madagascar. Oxmo Puccino → Ségou, Mali. Kaaris → Abidjan,
Côte d'Ivoire. The department number is a *claimed* home; the actual origins trace the former
French empire. That tension is the record.

**Sequence** — strictly chronological, 1994→2024, so the beat migrates from boom-bap through
the 2000s street-rap peak to trap and PNL's cloud-rap:

| # | Track | Where |
|---|---|---|
| 1 | Ministère A.M.E.R. — Un été à la cité | Sarcelles, 95 |
| 2 | Assassin — L'état assassine | Paris 18e |
| 3 | Suprême NTM — Qu'est-ce qu'on attend | Saint-Denis, 93 |
| 4 | Doc Gynéco — Dans ma rue | Clichy-sous-Bois, 93 |
| 5 | Kheops / Oxmo Puccino — Mama Lova | Paris 19e (b. Mali) |
| 6 | Ärsenik — Quelques gouttes suffisent | Sarcelles, 95 |
| 7 | Ideal J — Hardcore | Orly, 94 |
| 8 | Suprême NTM — Seine Saint-Denis Style | 93 |
| 9 | 113 — Tonton du bled | Vitry-sur-Seine, 94 |
| 10 | Lunatic — Le crime paie | Boulogne, 92 |
| 11 | Rohff — Qui est l'exemple ? | Vitry, 94 (b. Madagascar) |
| 12 | Mafia K'1 Fry — Pour ceux | Vitry/Orly, 94 |
| 13 | Booba — N°10 | 92 |
| 14 | Sinik — Une époque formidable | Sarcelles, 95 |
| 15 | Tandem — 93 Hardcore | Aubervilliers, 93 |
| 16 | Kery James — Banlieusards | Orly, 94 (b. Guadeloupe) |
| 17 | Kaaris — Zoo | Sevran, 93 (b. Côte d'Ivoire) |
| 18 | PNL — Le monde ou rien | Corbeil-Essonnes, 91 |
| 19 | Hugo TSR — Mauvais endroit | Paris 18e |

**Two nice accidents.** Ministère A.M.E.R.'s track sits on an album called ***95200*** —
Sarcelles' postcode, the thread stated as a title. And Lunatic's "Le crime paie" only resolved
on a compilation called *Boulbi neuf deux spécial Boulogne* — "Boulbi" is Boulogne, "neuf deux"
is 92. The department number is in the metadata.

**Verify caught two silent drifts** — the failure mode the recipe warns about. Ärsenik's "Boyz
N The Hood" returned **Jay-Z's "Big Pimpin'"**; Lunatic's "Pas l'temps pour les regrets"
returned an unrelated track called "Lunatic Dub." Both came back as apparent hits. Replaced
with "Quelques gouttes suffisent" and "Le crime paie."

**Scene discipline.** The everyplace list is *what Parisians play*, which is not the same as
*what Paris produced* — IAM, Fonky Family, Psy 4 de la Rime, Shurik'n and Akhenaton all appear
on it and are all **Marseille**. Excluded. Orelsan (Caen) excluded for the same reason.

**Cover:** grand-ensemble slab blocks at dusk from beside a motorway, sodium windows, no
landmark (`covers/periph.jpg`, seed 4471). Recipe 17's composition rule — newly added to
`knowledge/cover_style.md` — is *the place at its own eye level, the famous view refused*. The
first attempt (seed 9314) proved why the rule is needed: it returned a giant centered Eiffel
Tower, the exact postcard the playlist argues against. Architecture came back photoreal rather
than impasto, the documented drift.

**Possible tweaks:** all 19 artists were new to the ledger, so this is a cold-start scene —
if it lands, the obvious next pulls are IAM and Fonky Family as a **Marseille** counterpart
(Recipe 17 again, different city), or Ideal J → Kery James's solo arc via Recipe 18.

## 🤖 The river — blues, gospel & soul in order
**Link:** https://open.spotify.com/playlist/1lrNpFhmTODnanPOVOrR1V
**Built:** 2026-08-25 · **Recipe:** 14 — Genre chronology / lineage · **28 tracks · 1h31m**

**Why this recipe:** the ask was "explore more soul, roots and blues — I've listened to quite a
bit but without much direction or knowledge." That's not a discovery problem, it's a *map*
problem, and Recipe 14 is the only recipe here whose deliverable is a map: it teaches a genre
by walking it through time, and the chronological order **is** the product.

**The diagnosis that shaped it.** Checking the taste dump first was the whole game. The
known-artist set already contains Gary Clark Jr., Leon Bridges, Marcus King, Christone
"Kingfish" Ingram, Tedeschi Trucks, The Black Keys, Robert Cray, Buddy Guy, Durand Jones,
Nathaniel Rateliff, Otis Redding, Taj Mahal and Stevie Wonder — and almost nothing before
1960. **The knowledge is inverted:** the 2010s revival is well covered, the source is missing.
So the arc runs root → present and lands exactly where the listener already lives, which turns
the last era into a payoff rather than a lesson.

**Era trail** (28 tracks, strictly chronological; ordering is from known era, *not* Spotify
release dates — those report reissue years):

*Era 1 — The source, 1927–1937. One voice, one guitar, and the record of it.*
1. Blind Willie Johnson — Dark Was the Night, Cold Was the Ground (1927) — a slide guitar and a
   wordless moan; no lyrics at all, which is where every "the guitar answers the voice" trick
   in this playlist begins
2. Charley Patton — Pony Blues (1929) — the Delta's rhythmic foundation, percussive and shouted
3. Mississippi John Hurt — Stack O' Lee Blues (1928) — gentle syncopated fingerpicking; **this
   is the direct ancestor of the americana already in heavy rotation**
4. Robert Johnson — Cross Road Blues (1936) — the myth, but also the tightest writing of the era

*Era 2 — Electrified, 1944–1956. The Great Migration plugs in; Chicago replaces the porch.*
5. Sister Rosetta Tharpe — Strange Things Happening Every Day (1944) — gospel with a distorted
   electric guitar; rock and roll's actual first draft
6. John Lee Hooker — Boogie Chillen' (1948) — one chord, one foot, hypnotic
7. Muddy Waters — (I'm Your) Hoochie Coochie Man (1954) — the Chess template: Willie Dixon's
   words, a stop-time riff, a band instead of a man
8. Howlin' Wolf — Smokestack Lightnin' (1956) — the other pole; menace instead of swagger

*Era 3 — Gospel becomes soul, 1954–1964. The church's music with worldly words.*
9. Ray Charles — I've Got a Woman (1954) — **the literal invention of soul**: a gospel song
   ("It Must Be Jesus") with the object of devotion swapped. It scandalized people
10. The Staple Singers — Uncloudy Day (1959) — Pops Staples' tremolo guitar, the hinge between
    Delta blues and the gospel family group
11. Bobby "Blue" Bland — I Pity the Fool (1961) — the blues shouter learning to croon
12. Sam Cooke — A Change Is Gonna Come (1964) — the ceiling of what the form could carry

*Era 4 — Southern soul, 1965–1971. Stax, Muscle Shoals and the house-band era.*
13. Otis Redding — I've Been Loving You Too Long (1965) — **known anchor**
14. Aretha Franklin — Do Right Woman, Do Right Man (1967) — cut in Muscle Shoals with a white
    country rhythm section, which is the fact that explains this entire playlist
15. Etta James — I'd Rather Go Blind (1968) — same studio, opposite temperature
16. Wilson Pickett — Hey Jude (1969) — a Beatles cover that matters because the unknown session
    guitarist is **Duane Allman**; the solo here is why the Allman Brothers exist
17. Al Green — Tired of Being Alone (1971) — Memphis soul at its most weightless

*Era 5 — Roots, swamp and the message, 1968–1973. The river splits.*
18. Taj Mahal — Statesboro Blues (1968) — **known anchor**, and the arrangement the Allmans copied
19. The Band — The Weight (1968) — the moment this music becomes "americana"
20. Tony Joe White — Polk Salad Annie (1969) — swamp rock; country and soul refusing to separate
21. Bill Withers — Grandma's Hands (1971) — two minutes, almost no arrangement, complete
22. Curtis Mayfield — Move on Up (1970) — soul turns political and orchestral
23. Dr. John — Right Place Wrong Time (1973) — New Orleans' own tributary, second-line and voodoo

*Era 6 — The revival, 1992–2015. Where the current library starts.*
24. Junior Kimbrough — Sad Days, Lonely Nights (1992) — north Mississippi hill country, droning
    and modal; **the missing link to The Black Keys**, who covered him
25. Solomon Burke — Don't Give Up on Me (2002) — a 60s soul giant handed new songs by Costello,
    Waits and Van Morrison; the revival's founding document
26. Sharon Jones & the Dap-Kings — 100 Days, 100 Nights (2007) — Daptone rebuilding the Stax
    house band from scratch, and the source of the Menahan/El Michels sides in *Wordless*
27. Alabama Shakes — Hold On (2012)
28. Leon Bridges — River (2015) — **known anchor**, and a deliberate close: it's a gospel song,
    so the arc ends in the church it started in

**Deliberate omissions:** Motown is almost entirely absent (Stevie Wonder aside, who's already a
top artist). That's a choice, not a gap — Motown is a northern pop-soul tributary with its own
logic, and mixing it in would blur the southern gospel-blues river this set is tracing. Detroit
deserves its own chronology. Chuck Berry, Little Richard and the rock-and-roll branch are out
for the same reason: that's where the river forks away from this playlist, not along it.

**Filtering:** 20 of 28 new to the ledger; `--new-only` skipped Alabama Shakes, Bill Withers,
Etta James, Sharon Jones and The Band as already-known. Three more (Otis Redding, Taj Mahal,
Leon Bridges) are known anchors kept deliberately — Recipe 14 is education, not novelty, and a
chronology with holes where the familiar artists go is a broken chronology.

**Verification catch — the re-recording trap.** "Hoochie Coochie Man" first resolved to a 3:58
Muddy Waters track off *King of the Electric Blues* (1977). Right artist, right title, wrong
record: it's the 1977 remake, not the 1954 Chess single, and it would have put a disco-era
re-cut in the middle of the Chicago era. Pinned to the 2:46 original off *The Best of Muddy
Waters* instead. This is exactly the failure Recipe 14 warns about, and the reason release
dates are a cross-check rather than a sort key. One accepted compromise: Curtis Mayfield's
"Move on Up" exists on Spotify only as the 2:45 single edit — the 8:50 album version with the
long percussion break is the better track and simply isn't there.

**Tweaks:** If it should be shorter, Era 5 is the compressible one (Dr. John and Tony Joe White
are the color, not the spine). The obvious follow-ups: the Motown chronology this one refuses
to include; a **Recipe 18 family tree** off Muscle Shoals' Swampers (they play on tracks 14, 15
and half the country records already in the library); or a **Recipe 11** covers-and-originals
run, since this set is full of songs whose famous version isn't the first — Statesboro Blues,
Cross Road Blues, I'd Rather Go Blind.

**Cover:** the Recipe 8/14 morph composition — a river running from cold indigo mist into warm
amber light, cold-to-warm left to right, the chronology as a single unbroken sweep. Seed 5148,
third attempt: seeds 3312 and 7194 both painted a **wooden picture frame around the canvas**,
a new generator artifact worth knowing about — "full bleed edge to edge," "image fills the
entire square" and an explicit "no frame, no border, no picture frame" tail cleared it.

---

## 🤖 Far cry II — the harder lap
**Link:** https://open.spotify.com/playlist/0YpYdBNJp1seOxoPG0y7zw
**Built:** 2026-08-25 · **Recipe:** 19 — Far cry (second run) · **14 tracks · 1h25m**

**Why these:** The first Far cry (2026-07-15) ended its notes by naming its own sequel — "push
even further out (Carnatic vocal, Sardinian polyphony, harsh noise, gamelan) at the cost of
thinner handholds." This is that run. Nothing from the first lap repeats: no city pop, no
Ethio-jazz, no Tuareg, no Mongolian gallop, no Tuvan throat, no raga, no Qawwali, no Nordic,
no Bulgarian choir, no fado. Every one of the traditions the first pass *declined* is in here.

**The handhold discipline still holds** — "far" has to be defensible, so each pick names the
one thing that lets this listener in:

*Groove entry — unfamiliar places, familiar logic:*
1. DJ Rashad — Let It Go · *Rollin'* (Chicago footwork) — **handhold:** chopped soul samples,
   the same source material as the hip-hop half of the library, just at 160bpm
2. DJ Lag — Ice Drop (Durban gqom) — **handhold:** a minimal drum loop doing all the work
3. Men's chorus, South Bali — Kecak (Balinese monkey chant) — **handhold:** voice used as pure
   interlocking rhythm; it's a cappella cadence with the melody removed

*Intensity peak — where the handholds get thinnest:*
4. Tanya Tagaq — Uja · *Animism* (Inuit throat singing) — **handhold:** breath as percussion,
   and she comes at it with punk energy rather than preservation
5. Deafheaven — Dream House · *Sunbather* (blackgaze) — **handhold:** this is an Explosions in
   the Sky crescendo with screaming on top; the Wordless set proves the crescendo already lands
6. sunn O))) — Big Church · *Monoliths and Dimensions* (drone metal) — **handhold:** a sustained
   low note is what a pedal steel does in a swell, extended to nine minutes
7. Albert Ayler — Ghosts: First Variation · *Spiritual Unity* (free jazz) — **handhold:** Ayler's
   themes are hymns and marches; he plays a folk melody, *then* shreds it

*Deep middle — solo instruments, no rhythm section:*
8. Goro Yamaguchi — Moon Over the Desolate Castle (shakuhachi) — **handhold:** one breath
   instrument stating a melody plainly, the Wordless test applied to another continent
9. Kayhan Kalhor & Ali Akbar Moradi — Delight · *In the Mirror of the Sky* (Persian/Kurdish)
   — **handhold:** the kamancheh is a bowed fiddle, played with a fiddler's attack
10. Aruna Sairam — Tillana, Kalinga Nardhanam (Carnatic vocal) — **handhold:** improvisation
    over a fixed rhythmic cycle is a jazz solo over changes

*Ritual and polyphony — voices only:*
11. Gong Belaluan — Kebyar Ding I (Bali, **1928 recording**) — **handhold:** cyclic interlock,
    the same trance logic as a Menahan Street Band groove; the piece that named the style
12. Tenores di Bitti — Ballate a ballu tundu (Sardinian polyphony) — **handhold:** four
    unaccompanied male voices in close harmony = the gospel quartet under bluegrass
13. Baka Forest People of Southeast Cameroon — Eden Yelli 8 — **handhold:** hocketing is
    call-and-response

*The landing:*
14. Korean Folk Music Ensemble — P'ansori Shimch'ongga (10:04) — **the whole point of the
    sequence.** Pansori is one singer and one drummer telling a long narrative story: a
    daughter selling herself to buy her blind father's sight. It is a murder ballad in every
    respect but language. The set travels as far as it can and lands exactly on this profile's
    spine — storytelling — in a form that shares nothing else with it.

**Filtering:** all 14 new to the ledger; `--new-only` skipped nothing, which is the correct
outcome for this recipe — a Far cry run where picks are already known has failed.

**Verification catches — two searches returned the wrong artist entirely,** the worst failure
mode because both resolved to real, plausible tracks. Kayhan Kalhor's "I Was There" matched
**Gregory Alan Isakov — Big Black Car**, because Isakov's album is titled *This Empty Northern
Hemisphere* and the album field collided. Aruna Sairam's "Kalinga Nartana Thillana" matched a
2026 pop single called "Mangala" by an artist named Arena Salina. Neither would have been
caught by a URI-only check; both were caught by printing artist + album for every pick before
building. For traditional and non-Latin repertoire, **always browse the artist's catalog
directly** rather than trusting a title search.

**Tweaks:** The 10-minute pansori and the two nine-minute walls (Deafheaven, sunn O)))) make
this a sit-down listen, not background. A gentler edit swaps sunn O))) out and the 2:37 Baraka
kecak in. Still further out if wanted: Merzbow or Keiji Haino (no honest handhold), Georgian
Rustavi Choir polyphony, Sardinian launeddas, gagaku court music, Ghédalia Tazartès. The other
split the first run suggested — "groove-forward far" vs "vocal/ritual far" — is still unbuilt
and this set has enough of both to seed either.

**Cover:** the first Far cry cover was a campfire dissolving into cold mountains; this escalates
it — a warm ember ringed by a vast cold indigo-and-violet wilderness under a starfield, home
shrunk to a point. Seed 8830, third attempt: seeds 4471 and 2617 both came back photoreal
(landscapes usually take the impasto readily, but night scenes apparently pull toward
photography). Heavy palette-knife weighting plus "painted not photographed" fixed it. A faint
garbled signature scrawl appears in the bottom-right corner on every seed tried — small enough
to ignore at thumbnail size, worth noting as a recurring generator artifact.

---

## 🤖 Flow Heavy — the lyrical rap dig
**Link:** https://open.spotify.com/playlist/6HRytFzqZo4o7qYQUpqezb
**Built:** 2026-08-16 · **Recipe:** 6 — Last.fm lateral ladder, steered on a technique axis, finished with Recipe 9 (energy arc) · **20 tracks**
**Standing playlist — meant to be extended, not replaced.**

**Why these:** The request named a *technique*, not a genre — flow-heavy lyrical rap. That
distinction did most of the work. Similarity graphs answer "who sounds adjacent to Eminem,"
and the honest answer is Obie Trice, Yelawolf, NF and Joyner Lucas — the label/proximity
cluster, not the craft cluster. So the seeds were chosen for where they sit on the *flow*
axis rather than where they sit in the user's play counts: Eminem and Kendrick and Outkast
for the anchor, but also **Black Thought, Blackalicious and Freddie Gibbs**, and then a
second pass seeded on **Rakim, Pharoahe Monch, Elzhi and Aesop Rock** to open the
technique lineage properly. That second pass is what surfaced Big Daddy Kane, Kool G Rap,
Big L, Big Pun, Jeru, Organized Konfusion and Freestyle Fellowship — none of which the
first-pass seeds reached.

**Why the hip-hop side of the library was ready for this.** Outkast (523 plays), Eminem
(316), Kanye (306), Kendrick (274), Childish Gambino (945 all-time) are all long-term
anchors, but the two previous rap playlists — *Lateral hip-hop* (Jun 2026) and *Worldwide
Bars* — spent the obvious modern lyrical lane: Roots, Common, Black Star, Gibbs, JID,
Denzel Curry, Vince Staples, Smino, Little Simz. Nothing from either was reused. What was
left untouched was the whole **foundation** of technical rapping, which is where most of
this playlist lives.

**Structure — four movements (Recipe 9 arc):**

*Warm-up — jazzy, head-nod, low stakes:*
1. The Pharcyde — Runnin'
2. Souls of Mischief — 93 'til Infinity
3. Eric B. & Rakim — Follow the Leader — the source text; internal rhyme starts here
4. Freestyle Fellowship — Cornbread — jazz-hop flow acrobatics (tags: `Jazz Hop`, `underground hip-hop`)

*Build — New York technique:*
5. Big Daddy Kane — Ain't No Half-Steppin' — breath control as the whole point
6. Gang Starr — Above the Clouds
7. Nas — N.Y. State of Mind — **anchor** (already known)
8. Jeru The Damaja — D. Original
9. Big L — Ebonics — pure wordplay
10. Big Pun — Twinz (Deep Cover 98) — the multisyllabic peak of the form

*Peak:*
11. Pharoahe Monch — Simon Says
12. Busta Rhymes — Gimme Some More — cadence with almost no melody left
13. Big K.R.I.T. — Mt. Olympus — the southern line back to Outkast
14. JAY-Z — Renegade — **anchor** (the Eminem verse)
15. Kendrick Lamar — Rigamortus — **anchor**; a flow exercise over a jazz loop

*Landing — modern lyricism, soul-forward:*
16. Lupe Fiasco — Mural — **anchor**; nine minutes, no hook, no chorus
17. Elzhi — Detroit State of Mind — deliberately answers #7
18. Outkast — Aquemini — **anchor**
19. Rapsody — Power (feat. Kendrick Lamar)
20. Oddisee — That's Love — lands on the soul/Daptone side of the library

**Verification caught a real one.** `search-verify` returned a URI for Kool G Rap & DJ
Polo's "Men at Work," but `verify_detail` showed it had loose-fallen back to "Fast Life
(with Nas)" — a different song, and one that would have double-booked Nas. The classic
Kool G Rap catalog is patchy on Spotify (the *Wanted: Dead or Alive* era mostly isn't
there, and what is comes via re-release comps). Replaced with **Jeru The Damaja — D.
Original**, same Premier-produced lane. Jeru's "Come Clean" was also rejected: the only
version on *The Sun Rises In The East* is tagged "E New Y Radio." Lesson worth keeping:
on 90s rap catalog, `search-verify` alone is not enough — detail-check every pick.

**16 of 20 new to the ledger.** `--new-only` skipped Kendrick, Lupe, Nas and Outkast,
which is correct — those four are the anchors, deliberately placed so the set has home
ground.

**How to extend it (this is a standing playlist).** The technique cluster is far from
spent. Next in line: Organized Konfusion "Stray Bullet" (verified, held back only because
Pharoahe already appears), MF DOOM/Madvillain, Ras Kass, Canibus, Masta Ace, Blu & Exile,
Skyzoo, Mick Jenkins, Saba, Isaiah Rashad, Joey Bada$$, Cordae, Danny Brown, Talib Kweli,
Mos Def, GZA, Roots Manuva, CunninLynguists, Brother Ali. The two obvious *sub*-angles if
this wants to split later: a pure speed/cadence set (Twista, Bone Thugs, Tech N9ne, Busta)
and a pure density/vocabulary set (DOOM, Aesop Rock, billy woods, Open Mike Eagle) —
they're different skills wearing the same label.

**Cover:** a night city avenue receding outward toward a bright glowing horizon, fire
escapes and steam through streetlight — the discovery-ladder composition (a path winding
outward from a warm center); brass gold against concrete grey and blue shadow, seed 9102.
Off-brand in the same way the Recipe 33 cover was: architecture pulls the generator
photoreal no matter how hard the impasto line is weighted. Two attempts, second kept for
being legible at thumbnail size.

## 🤖 Wordless — the voice removed
**Link:** https://open.spotify.com/playlist/0KO8cLKGHu5Ff9YQUGrEhQ
**Built:** 2026-08-15 · **Expanded:** 2026-08-24 · **Recipe:** 33 — Wordless (first run of the
recipe) · **38 tracks · 3h08m**

**Why these:** Recipe 33 is a one-axis experiment, not a reach. The profile is overwhelmingly
lyric-forward — narrative songwriting is the spine of nearly everything in heavy rotation —
which means the wordless half of music is under-sampled by *habit*, not by taste. So: remove
the lead vocal, keep every other preference intact (acoustic string texture, live playing,
harmonic warmth, groove). That's a much better bet than a genuine anti-bubble reach.

**What the lyric was carrying, and what stands in for it.** For this listener the voice
delivers narrative and intimacy — a person in the room. So the set is built almost entirely
from **melody-led playing that phrases like singing**, not texture. Every pick has something
doing the job a voice would: Jerry Douglas's dobro and Ry Cooder's slide both bend and slur
like speech; Yusef Lateef's flute states a melody as plainly as a lyric; the Stax and Daptone
sides put the horn line where the hook would be. Ambient is capped at 2 and both sit at the
very end, after the voice-substitute has already done its work.

**Laddered outward, the way Recipe 1 does it** — each rung one step further from the library:

*Rung 1 — string band (one step out; this is already the shelf, minus the singing):*
1. Nickel Creek — Scotch & Chocolate · *Why Should the Fire Die?* — **known anchor**
2. Tony Rice — Manzanita (1979) — the flatpicking source text
3. Punch Brothers — Flippen (The Flip)
4. Béla Fleck and the Flecktones — Sinister Minister
5. Jerry Douglas — Patrick Meets the Brickbats · *Lookout for Hope*

*Rung 2 — solo/slide guitar, where the melody carries alone:*
6. William Tyler — Highway Anxiety · *Modern Country* — americana with the singer subtracted
7. Ry Cooder — Paris, Texas (1985) — the hinge into film score

*Rung 3 — instrumental soul, the groove taking over from the melody:*
8. Booker T. & the M.G.'s — Time Is Tight
9. Menahan Street Band — Make the Road by Walking
10. El Michels Affair — C.R.E.A.M. · *Enter the 37th Chamber* — the tie back to the hip-hop
    half of the library: a Wu-Tang song with the rapping replaced by strings

*Rung 4 — jazz that sings:*
11. Yusef Lateef — Love Theme from Spartacus · *Eastern Sounds*
12. Keith Jarrett — Köln, January 24, 1975, Part II c — **known anchor**, and the shortest
    movement of the four (6:54) so it fits a playlist slot

*Rung 5 — the far end:*
13. Explosions in the Sky — Your Hand in Mine — **known anchor**
14. Nils Frahm — Says · *Spaces* (ambient 1 of 2)
15. Jóhann Jóhannsson — Flight from the City · *Orphée* (ambient 2 of 2)

**Filtering:** 12 of 15 new to the ledger; `--new-only` skipped the three known anchors
(Nickel Creek, Keith Jarrett, Explosions in the Sky), which are deliberately there as proof
the thread starts on home ground.

**Verification catches — the recipe's trap categories are real.** Keith Jarrett's "Pt. II c"
first resolved to *Around the Köln Concert, Vol. 1 (Dezember 15, 2006)*, a different release
entirely, and the loose fallback then returned Part I (26 minutes) instead. Fixed by listing
*The Köln Concert*'s tracks directly and taking the URI off the real album. No karaoke or
"instrumental version" masters got through — every album field was checked.

**Tweaks:** Alice Coltrane, Kamasi, Colin Stetson, Mogwai, Sigur Rós, Hiroshi Yoshimura and
Rodrigo y Gabriela are all obvious Recipe 33 picks and all already in the ledger from earlier
runs, which is why the set leans string-band and soul rather than spiritual jazz — that lane
is largely spent. Marisa Anderson and Dirty Three were cut for length and would be the first
two added back. The sequel worth building is the inverse: **a cappella / voice-only**, same
one-axis logic pointed the other way.

**Cover:** an empty lit theatre stage, no performer — the voice-removed composition. Note the
style drifted: four generations all came back photoreal rather than impasto, so this one is
off-brand for the painterly system. Worth a retry with a different seed. Seed 5507.

### Expansion — 2026-08-24 (15 → 38 tracks)

Asked for "bigger and bolder," so this was **rebuilt as one arc rather than appended to** —
the original 15 all stayed, but the running order was replaced whole (same playlist, same
link, same cover) because the old set already ended at its far edge and anything bolder
tacked on after the ambient close would have landed after the exit music.

**What "bolder" meant in practice.** The first run was deliberately conservative: it stayed
close to the shelf and capped the reach. Three things changed.

1. **Solo guitar became its own movement.** John Fahey, Leo Kottke, Marisa Anderson and Bill
   Frisell all play alone — the format where a missing voice is loudest, and where the
   "phrases like singing" test is hardest to fake.
2. **A new lane: desert and score.** Calexico → Morricone's "Man with a Harmonica" → Nick Cave
   & Warren Ellis's "Song for Bob" → Dirty Three. This is the strongest fit in the whole set
   and the first run missed it entirely: Morricone's harmonica is written as a *speaking
   character*, and Warren Ellis's violin does narrative work that no ambient pad can.
3. **The spiritual-jazz call was reversed.** The original notes skipped Alice Coltrane, Pharoah
   Sanders and Mogwai because they were "already in the ledger from earlier runs." That's a
   discovery-log fact, not a musical one — the ledger is for filtering *new* candidates, not
   for vetoing the right track. Journey in Satchidananda belongs here.

**New sequence (23 added, existing 15 marked ·):**

*String band (1–8):* · Nickel Creek · Tony Rice · **Doc Watson — Black Mountain Rag** (1:32,
the source text) · Punch Brothers · Béla Fleck · Jerry Douglas · **Billy Strings — Guitar
Peace** · **Julian Lage — Boo's Blues**

*Solo & slide guitar (9–14):* **John Fahey — Poor Boy Long Ways From Home** · **Leo Kottke —
Vaseline Machine Gun** · **Marisa Anderson — Cloud Corner** · William Tyler · Ry Cooder ·
**Bill Frisell — Throughout**

*Desert & score, the new lane (15–18):* **Calexico — Minas de Cobre** · **Ennio Morricone —
Man with a Harmonica** · **Nick Cave & Warren Ellis — Song for Bob** · **Dirty Three — Sue's
Last Ride**

*The pivot (19):* **Allman Brothers — In Memory of Elizabeth Reed** (Fillmore, 13:07) — the
point where the set stops being polite.

*Instrumental soul & funk (20–25):* Booker T. · **The Meters — Cissy Strut** · **Budos Band —
Chicago Falcon** · Menahan Street Band · El Michels Affair · **Khruangbin — August 10**

*Jazz that sings, pushed further out (26–33):* **Herbie Hancock — Cantaloupe Island** ·
**Ahmad Jamal — Poinciana** (Pershing '58) · Yusef Lateef · **Mulatu Astatke — Yèkèrmo Sèw** ·
**Alice Coltrane — Journey in Satchidananda** · **Pharoah Sanders — Astral Traveling** ·
**Ali Farka Touré & Toumani Diabaté — Debe** · **Danish String Quartet — Æ Rømeser**

*The far end (34–38):* Keith Jarrett · Explosions in the Sky · **Mogwai — Auto Rock** ·
Nils Frahm · Jóhann Jóhannsson — ambient still capped at 2, still last.

**Filtering:** 18 of 23 new to the ledger; `--new-only` skipped Bill Frisell, Billy Strings,
Khruangbin, Mulatu Astatke and The Budos Band as already-known.

**Verification catches (the wrong-master trap, twice).** Both resolved to a real track that
was the wrong recording: Kottke's "Vaseline Machine Gun" came back off a 1997 compilation
(pinned to the *6- and 12-String Guitar* original instead), and "Poinciana" returned a 4:33
Ahmad Jamal studio take rather than the 8:08 *At the Pershing* live version that is the entire
reason the song is famous. `search_verify` alone would have accepted both. No karaoke or
instrumental-version masters got through.

**Still queued:** Colin Stetson, Tortoise, Sun Ra, Hailu Mergia, Väsen, Godspeed. Description
updated; cover unchanged (still the off-brand photoreal stage — the retry is still owed).


---

## 🤖 The room Dave Cobb built
**Link:** https://open.spotify.com/playlist/2GG66xLF8zDo4aVfU6kRxH
**Built:** 2026-08-15 · **Recipe:** 31 — Producer signature (first run of the recipe) · **14 tracks**

**Why these:** First run of Recipe 31, and the anchor picked itself. Two of the top three
long-term artists — Isbell and Sturgill — made their defining records in the same room with
the same producer, and so did Brandi Carlile, who's also top-20. Dave Cobb isn't a guess or
a similarity edge; he's a credit sitting under a third of the americana shelf, and following
it reaches artists no similarity graph connects, because a producer's records share a room
long before they share a genre tag.

**The fingerprint** — three traits that recur across all fourteen years:
- **Live-tracked bands, minimal overdubs.** Cobb cuts the band playing together and keeps the
  take. Bleed between mics is the point, not a defect to be fixed.
- **Dry, close, un-gated drums.** No 1980s reverb tail, no sample replacement — the kit sounds
  like a kit in a room with a wood floor. It's the fastest way to hear his hand.
- **One voice, forward and unsweetened.** Vocals sit high with visible breath and room tone.
  Almost no doubling, almost no tuning. "Cover Me Up" is the extreme case and the reason
  Southeastern sounds the way it does.

A fourth, quieter one: he tends to *subtract*. Where Nashville adds a string pad, Cobb leaves
the hole.

**Structured chronologically** — this is a career, so it reads as one:

1. Shooter Jennings — 4th of July (2005) · *Put the "O" Back in Country* — the first big one
2. Whiskey Myers — Ballad of a Southern Man (2011) · *Firewater*
3. Jason Isbell — Cover Me Up (2013) · *Southeastern* — **known anchor**, the room at its barest
4. Sturgill Simpson — Turtles All the Way Down (2014) · *Metamodern Sounds* — **known anchor**
5. Nikki Lane — Right Time (2014) · *All or Nothin'*
6. Rival Sons — Open My Eyes (2014) · *Great Western Valkyrie* — proof it isn't a country trick
7. Anderson East — Satisfy Me (2015) · *Delilah* — the soul detour
8. A Thousand Horses — Smoke (2015) · *Southernality*
9. Lori McKenna — Wreck You (2016) · *The Bird & the Rifle* — the subtraction trait, naked
10. Ashley Monroe — Hands on You (2018) · *Sparrow*
11. Amanda Shires — Parking Lot Pirouette (2018) · *To the Sunset*
12. John Prine — Summer's End (2018) · *The Tree of Forgiveness*
13. The Highwomen — Redesigning Women (2019) · *The Highwomen*
14. Yola — Faraway Look (2019) · *Walk Through Fire* — the furthest the room ever traveled

**Filtering:** 12 of 14 are new to the ledger. `--new-only` correctly skipped four as
already-known (Isbell, Sturgill, Anderson East, The Highwomen — the latter two through the
Carlile/Shires side of the library rather than direct plays), logging 10.

**Tweaks:** Chris Stapleton's *Traveller*, Colter Wall's self-titled, Zac Brown Band's
*The Foundation* and Brent Cobb's *Shine On Rainy Day* are all Cobb records and all deliberately
cut — already in the ledger or the taste dump, so they'd pad the run without adding anything.
Marcus King's *El Dorado* (2020) and Lake Street Dive's *Side Pony* (2016) were cut for the same
reason, though *Side Pony* is the best argument that Cobb isn't only an americana producer.
If the set feels too rootsy, swap A Thousand Horses for Lake Street Dive's "Call Off Your Dogs."
The recipe's obvious sequel is the counter-anchor: **Ferguson & Ross-Spang** — Isbell's *Weathervanes*
and Sturgill's *A Sailor's Guide* both left Cobb, and hearing the same two artists in a
different room is the sharpest possible test of whether the fingerprint is real.

**Cover:** a vintage ribbon microphone and an amp in the corner of a warm empty studio live
room, late light across the floorboards — the producer-signature composition (one room many
records passed through); amber and gold, impasto oil, no text, seed 88214.

---

## 🤖 Canon crawl — a path through the 300
**Link:** https://open.spotify.com/playlist/5r923jFJaJAPxKyWLNtdI2
**Built:** 2026-08-02 · **Recipe:** 35 — Canon crawl (first run of the recipe) · **16 tracks**

**Why these:** New recipe, built around Paste's *300 Greatest Albums of All Time*. The pool
is closed — every pick must come from that list — so the recipe adds nothing by *finding*
albums; it adds value by navigating. A 300-album list is a wall, and the deliverable is a door.

**The overlap is more interesting than the list.** Tiered against 13 years of merged history
(`cli.py canon-snapshot`): 218 of the 300 artists are already yours, but only **31** albums
have real depth (≥15 plays), **103** were brushed once on shuffle, **46** are *near-misses* —
artist you demonstrably love, record you never opened — and **120** are genuinely unheard.
The near-miss tier is the find. Dolly Parton: 66 plays, zero of *Coat of Many Colors*. Stevie:
52 plays, zero of *Innervisions*. Dr. Dre 31/0 on *The Chronic*, Willie 26/0 on *Red Headed
Stranger*, *Sgt. Pepper* 47/0. Those are near-zero-risk, high-payoff picks and there are 46 of
them, so the recipe re-runs for a long time without repeating.

**Structured as an ascent** — three acts, walking outward, so you can't name the moment it
stops being familiar:

*Act I — home (lived-in anchors):*
1. Jason Isbell — Elephant · *Southeastern* (#154, 126 plays)
2. Kacey Musgraves — Slow Burn · *Golden Hour* (#177, 105 plays)
3. Nina Simone — Ne Me Quitte Pas · *I Put a Spell on You* (#85, 17 plays) — the hinge. A
   record you already play, but the track is in French, so the turn outward happens while
   you're still on home ground.

*Act II — near-miss (the core):*
4. Dolly Parton — Coat of Many Colors (#267) · 66 artist plays, 0 album
5. Willie Nelson — Time of the Preacher · *Red Headed Stranger* (#117) · 26/0
6. Bob Dylan — Visions of Johanna · *Blonde on Blonde* (#74) · 30/0
7. Billie Holiday — I'm a Fool to Want You · *Lady in Satin* (#32) · 25/0
8. Stevie Wonder — Living for the City · *Innervisions* (#56) · 52/0
9. Fiona Apple — Paper Bag · *When the Pawn…* (#269) · 14/0

*Act III — unheard (the far end):*
10. Erykah Badu — On & On · *Baduizm* (#77)
11. D'Angelo — Untitled (How Does It Feel) · *Voodoo* (#81)
12. Milton Nascimento & Lô Borges — Tudo O Que Você Podia Ser · *Clube da Esquina* (#9)
13. Shin Joong Hyun & Yup Juns — 미인 (Beautiful Woman) (#281) — Korean psych, 1974
14. Camarón — La Leyenda del Tiempo (#291) — the record that broke flamenco open
15. Alice Coltrane — Journey in Satchidananda (#80)
16. Hiroshi Yoshimura — Blink · *Music for Nine Post Cards* (#278) — ambient, no exit music

**Quotas met:** 4 non-Anglophone (French, Portuguese, Korean, Spanish) against a floor of 3;
≤2 per artist (all 16 distinct); 5 picks from the list's bottom third (rank 200+); all four
tiers represented.

**Misses / catches:** two verification saves. "Living for the City" first resolved to *The
Definitive Collection* rather than *Innervisions* — a compilation isn't the album, so it was
re-searched album-scoped. And the Korean entry returned three plausible wrong answers (a 1987
greatest-hits, two *Tribute To 신중현* covers) before the original 1974 pressing; the release
year is what settles it. Camarón is the 2018 remaster of the 1979 album, which the recipe
allows (remaster fine, re-recording not).

**Ledger:** 9 skipped as known, **7 logged** as genuinely new — the correct split for a recipe
whose middle act is deliberately built from artists you already love.

**A bug this run caught:** Erykah Badu tiered as *unheard* on the first pass — 1 play in 13
years of export — but `--new-only` flagged her as known, because she's in the current taste
dump's `top_tracks`. The export ends at its last export date; the Spotify API sees newer plays.
`canon_list.py` now cross-checks `known_listened_artists()` so no artist you demonstrably know
is ever reported as unheard. Locked by a regression test.

**Tweak ideas:** the middle act could be a whole playlist on its own — *The Chronic*, *Sgt.
Pepper*, *Lemonade*, *At Folsom Prison*, *Amazing Grace*, *Reasonable Doubt*, *Hejira* all
qualify and none made this cut. A pure Act-III run (all 120 unheard, no anchors) would be the
hard version. Deliberately skipped: Mahmoud Ahmed's *Éthiopiques Vol. 7*, because the
saxophone playlist just visited Ethiopiques Vol. 14 and it would read as a rerun.

**Cover:** a weathered stone staircase climbing from a warm lamplit valley through mist to a
luminous ridge — the discovery-ladder composition (a path winding outward from a warm glowing
center), amber at the base shifting to indigo at the summit. Seed 300, `covers/canon_crawl.jpg`.

---

## 🤖 Before the banjo — your 2015–2018 self
**Link:** https://open.spotify.com/playlist/5bX9OtIxDuSLbgghUk7Ffj
**Built:** 2026-07-31 · **Recipe:** 29 — Forgotten-favorites revival, *era-anchored* variant · **22 tracks**

**Why these:** The Apple Music merge didn't just patch a hole in a chart — it recovered a
version of your taste that the Spotify-only record couldn't see. 2015–2018 went from 891
plays to 13,700, and what showed up is a person who listened to almost none of what you
listen to now. No americana in the top ranks, no outlaw country, no bluegrass. Instead:
Scottish synth-pop, London dance producers, *Yeezus*, and the 2015 soul revival. That
contrast is the whole playlist — this isn't "old songs," it's a different palette entirely.

**The selection rule was arithmetic, not taste.** For every artist I counted plays in
2015–2018 against plays in 2023–2026 and kept only the ones that fell off a cliff.
Macklemore & Ryan Lewis: 300 → 0. Cherub: 200 → 0. Jamie xx: 136 → 0. Disclosure: 76 → 0.
Muse, Justice, The Chainsmokers, Major Lazer, alt-J, Empire of the Sun, St. Vincent, Sia,
Pogo, Edward Sharpe — all zero in the last four years. Artists who *survived* the era
transition got cut even when the early counts were huge: Childish Gambino (588 early, but
168 recent), the Avetts (354/149), Guster, Daft Punk, Leon Bridges, Outkast, Taylor Swift.
They're not forgotten, so they're not the story.

**Sequenced in five movements** rather than by play count:

1. **Synth-pop opening** (1–4) — Empire of the Sun, CHVRCHES, Passion Pit, M83. "The Mother
   We Share" was your #1 non-household track of the era at 57 plays; "Midnight City" at 56.
2. **The dance floor** (5–8) — Major Lazer, Jamie xx, Disclosure, Cherub. "I Know There's
   Gonna Be (Good Times)" (57) and "Latch" (52) are two of the three biggest single-track
   counts in the whole window, and both are at *literally zero* since 2022.
3. **Hip-hop / late night** (9–13) — Big Grams, "Blood On the Leaves" (53) and Kanye at 254
   early plays vs. 3 recent, Nico Segal's *Surf*, Frank Ocean's *Blonde*, The xx.
4. **Soul and rock** (14–17) — Alabama Shakes, St. Paul & The Broken Bones, Muse, alt-J.
   St. Paul is the one thread that actually connects forward to where you ended up.
5. **The drift out** (18–22) — Grimes, Beach House, In The Valley Below, First Aid Kit,
   Edward Sharpe. "Peaches" is a curiosity: 36 plays and it's the *only* track by that band
   you've ever played. "Home" closes it because it's the one song here that already sounds
   like the direction you were heading.

**Receipts:** every pick is your own most-played track by that artist in the window, counted
directly off the merged event stream (`_iter_events`, household filtered), not off the
summary's top-150 — the tail artists don't reach that list. 22/22 verified via `search_verify`
with zero match drift.

**Ledger:** `--new-only` correctly skipped all 22 as already-known. That's the right result —
this recipe revives, it doesn't discover, and logging it would have re-created exactly the
mislabeling that got purged in July.

**Tweak ideas:** the deliberate cuts were The Chainsmokers ("Closer", 27 plays — era-accurate
but it dates the playlist rather than flattering it), Marky Mark's "Good Vibrations" (36 plays,
reads as a party artifact), and Pogo's "Wishery" (35, a Disney mashup that breaks the arc).
Hamilton is absent for the same reason — 40 plays in 2016, but it's a cast recording, not a
mood. If you want the harder-edged version, swap the closing three for Justice's "Genesis",
St. Vincent's "Birth In Reverse", and Radiohead's "Daydreaming". A 2019–2021 sequel would be
a genuinely different record — that's the window where the americana turn actually happens.

**Cover:** distant neon city lights across dark still water, seen from an empty near shore —
receding-vista composition for a rediscovery recipe (the past, lit but at a distance).
Seed 2016, `covers/before_the_banjo.jpg`.

---

## 🤖 One horn, many worlds — the saxophone
**Link:** https://open.spotify.com/playlist/6gBkNK9dMlhippO0gpa8Kz
**Built:** 2026-07-29 · **Recipe:** 30 — Instrument portrait (first run of the recipe) · **15 tracks**

**Why these:** Recipe 30's premise is to hold one *timbre* fixed and let genre, era and
geography all move. The saxophone is close to the ideal test case — it was invented in the
1840s for military bands, was rejected by the orchestra, and then got adopted by nearly every
Black American vernacular music in turn before traveling to Lagos, Douala and Addis Ababa.
That's a lineage, not a genre. Almost none of it is in your library: 11 of 15 artists are
new on both axes (taste dump *and* ledger), which is a high yield for a recipe that isn't
even trying to be a discovery ladder.

**The lineage, in order:**
1. Sidney Bechet — Blue Horizon — New Orleans soprano; the sax's first great soloist, pre-Armstrong vibrato
2. Coleman Hawkins — Body and Soul (1939) — the record that made the tenor a *solo* instrument
3. Charlie Parker — Now's the Time — bebop; the sax as the fastest mind in the room
4. John Coltrane — Acknowledgement — the modal/spiritual summit, the horn as prayer
5. Pharoah Sanders — The Creator Has a Master Plan — free jazz; overblowing as pure cry
6. King Curtis — Memphis Soul Stew — the honk. Same instrument, now a party engine
7. Jr. Walker & The All Stars — Shotgun — Motown, sax as frontman rather than sideman
8. Manu Dibango — Soul Makossa — Cameroon; the riff that crossed back to New York
9. Fela Kuti — Zombie — Lagos; Fela's own horn inside a political machine
10. Getatchew Mekuria — Shellela — Addis Ababa; the sax playing a *warrior's vocal chant*, no jazz phrasing at all
11. Bruce Springsteen — Jungleland — Clarence Clemons; rock's romantic monument
12. Kendrick Lamar — For Free? (Interlude) — Terrace Martin puts bebop panic back in the vernacular
13. Kamasi Washington — Change of the Guard — LA, the maximalist revival
14. Sons of Kemet — My Queen Is Harriet Tubman — London now: sax, tuba, two drummers
15. Colin Stetson — The stars in his head — solo bass sax, circular breathing, one man as an orchestra

**Seams:** strict lineage order, which means the energy arc is a *consequence* rather than a
design — the first five build to Coltrane/Pharoah, track 6 deliberately breaks the reverence
(the honk is the point), the African run is the widest turn, and Stetson closes by dissolving
the instrument into texture. Track 10 is the hinge: Getatchew learned the horn without ever
hearing American jazz phrasing, so it's the one place the instrument sounds genuinely
un-adopted.

**Anchors vs. new:** Coltrane, Hawkins, Springsteen and Kendrick are already yours — they're
the evidence the thread is real, and `--new-only` correctly skipped all four. The other 11
logged.

**Misses / catches:** 15/15 verified, but one match drifted — searching Getatchew Mekuria's
"Aynotchesh Yeregal" returned a *different* track of his ("Almaz yeharerwa"), which
Recipe 30's guardrail treats as a miss. Re-verified against the Ethiopiques Vol. 14
tracklist and "Shellela" came back as an exact title match. Two picks sit on compilations
rather than original pressings (Bechet on a *Best Of*, Parker on *Now's The Time: The
Genius Of…*), so the Parker cut may be the 1953 re-recording rather than the 1945 side.

**Tweak ideas:** the deliberate omissions are the smooth-jazz/pop-sax station (Gerry
Rafferty, Kenny G) — a real chapter in the instrument's story that would read as a joke
here — and Gato Barbieri, who'd have been a fourth "far" station past the recipe's cap of
three. Swap Kamasi for Nubya Garcia if the London section should be the newer end.

**Cover:** `covers/sax_lineage.jpg`, seed **3041** — panoramic dusk street with a single
brass horn, per the new Recipe 30 composition rule (journey across scenes).

---

## 🤖 Alive — a jam band set list
**Link:** https://open.spotify.com/playlist/67FgyblAzZlAjhf3tJGYwr
**Built:** 2026-07-27 · **Recipe:** 22 — Alive (definitive live cuts), jam-band variant · **16 tracks**

**Why these:** Recipe 22 swaps the *recording*, not the song — zero-risk discovery aimed at
the live/raw-energy preference in `discovery_heuristics.md`. This run narrows the seed pool
to the jam-adjacent bands already in the library (Wood Brothers, Billy Strings, Tedeschi
Trucks, Gov't Mule, Rateliff, Stringdusters, JJ Grey, Trey Anastasio, Khruangbin, The Band)
and takes each artist's live release instead of the studio cut. The Wood Brothers earn three
slots because they're the deepest well in the history — "I Got Loaded" is the #1 all-time
non-household track at 135 plays, and *Live at the Barn* has both it and "Postcards from Hell."

**The set, in order:**
1. Gov't Mule — Mule (*Live at the Roseland Ballroom*) — riff opener
2. Billy Strings — Dust in a Baggie (*Live Vol. 1*, Wilkes-Barre 12/15/23)
3. The Infamous Stringdusters — Fork In The Road (*We'll Do It Live*)
4. The Wood Brothers — I Got Loaded (*Live at the Barn*)
5. The Wood Brothers — Postcards from Hell (*Live at the Barn*)
6. Nathaniel Rateliff & The Night Sweats — Howling At Nothing (*Live at Red Rocks*)
7. JJ Grey & Mofro — Brighter Days (*Brighter Days (Live)*) — swampy breath
8. Tedeschi Trucks Band — Midnight In Harlem (*Everybody's Talkin'*) — first peak
9. Khruangbin — People Everywhere (*Live at Stubb's*) — groove reset
10. The Wood Brothers — Luckiest Man (*Live, Volume 1: Sky High*) — quiet center
11. Billy Strings — Away From The Mire (*Live Vol. 1*, Austin 6/2/23) — the long build
12. Trey Anastasio — First Tube (*TAB at the Fox Theater*) — instrumental peak
13. Tedeschi Trucks Band — Space Captain (*Mad Dogs & Englishmen Revisited, LOCKN' 2015*)
14. Gov't Mule — Soulshine (Angel Orensanz Center, NYC 12/28/2008) — lighters up
15. Nathaniel Rateliff & The Night Sweats — S.O.B. (*Live at Red Rocks*, w/ Preservation Hall Jazz Band) — encore
16. The Band — The Weight (*Rock of Ages*, Academy of Music 1971) — house lights

**Seams:** shaped as one continuous show rather than a mood arc — barn-burner opening run,
a soul/blues middle that breathes, an instrumental peak at First Tube into the communal
Space Captain, then two encores and a closer. The Khruangbin cut is the one stylistic
outlier (Thai-funk groove among roots bands) but it lands where a set needs a palate
cleanser.

**Misses:** Taj Mahal, Marcus King, Lake Street Dive and Sturgill Simpson were all seeded
and dropped — each returned a studio album on verification (Sturgill's *Cuttin' Grass* is a
bluegrass re-record, not a live take). Recipe 22's acceptance bar treats a wrong album as a
miss, so they're out rather than faked.

**Tweak ideas:** a Grateful Dead / Phish anchor would make this read more canonically
"jam band," but neither is in the library — that'd be a Recipe 19 (far cry) job instead.
If the Wood Brothers triple is too heavy, "Luckiest Man" is the droppable one.

**Ledger note:** logged 0 new artists, correctly — Recipe 22 surfaces new *recordings* of
known artists. Two Gov't Mule records slipped past `--new-only` and were purged; cause was a
gap in `known_listened_artists()` (it never walked `top_tracks`), fixed in the same commit.

**Cover:** a night festival stage bathed in amber stage-wash, empty microphone stands and a
drum kit in a haze of lit dust, warm glow swelling outward into humid dark — Recipe 22 has no
entry in the composition table, so it borrows "occasion / mood set" (a single immersive scene
of the occasion). Warm amber/burnt orange against deep indigo dusk, impasto oil, no text,
**seed 2707**.

---

## 🤖 Title Chain — Match Day
**Link:** https://open.spotify.com/playlist/6qJfPTnXFEbJn2def7nLyU
**Built:** 2026-07-19 · **Recipe:** 25 — Title chain (the wordplay game), soccer variant · **14 tracks**

**Why these:** Recipe 25 as written chains titles word-to-word; this run bends the rule
to a themed vocabulary chain instead — every title contains a word that's also a piece of
soccer vocabulary, and the *sequence* of those words narrates one full match from kickoff
to final whistle. Musical picks lean on your Americana/soul/classic-rock lanes so it still
sounds like your playlist and not a novelty reel.

**The chain, in order (linking soccer word in caps):**
1. **KICK** — The Avett Brothers, Kick Drum Heart (kickoff)
2. **PASS** — Iron & Wine, Passing Afternoon
3. **RUN** — Bruce Springsteen, Born to Run
4. **CROSS** — Robert Johnson, Cross Road Blues
5. **SHOT** — Original Broadway Cast of Hamilton, My Shot
6. **SAVE** — Jelly Roll, Save Me (the keeper comes up big)
7. **CORNER** — Common, The Corner
8. **HEADER** — The Fray, Over My Head (Cable Car)
9. **FREE (KICK)** — Zac Brown Band, Free
10. **WALL** — Pink Floyd, Another Brick in the Wall, Pt. 2 (the defensive wall)
11. **BALL** (in the net) — Jerry Lee Lewis, Great Balls of Fire — goal!
12. **CELEBRATION** — Kool & The Gang, Celebration
13. **FULL TIME** — Semisonic, Closing Time
14. **CHAMPIONS** — Queen, We Are the Champions

**Seams:** order is the whole point here (match narrative, not mood arc) — energy still
rides a natural curve: mid-tempo build through the match action, a horn-driven peak at the
goal/celebration pair, then a wind-down through "Closing Time" into the anthemic closer.
Cast mostly outside your usual clusters (classic rock, soul, a Broadway cut) since the
concept needed recognizable soccer-adjacent anthems more than deep cuts — flagged in the
description as chain order, not a taste-matched set.

**Tweak ideas:** could tighten to a strict 90-minutes-elapsed structure (first half /
halftime / second half / stoppage time) if a longer, more literal match arc is wanted later.

---

## 🤖 Back in Action — a recovery story
**Link:** https://open.spotify.com/playlist/3aHHEs8tQB3V46PyTzFAEM
**Built:** 2026-07-16 · **Recipe:** 26 — The concept album (narrative sequence) · **10 tracks**

**Why these:** A get-well gift for your brother after spinal surgery — the first Recipe 26
run, and the first playlist cast for someone *else*: broad crowd-pleasers instead of your
clusters, per your call, with a mixed tone (sincere spine, pun chapters placed where they
lift). The story is the surgery itself, diagnosis → comeback, and order is load-bearing.

**The chapters, in order:**
1. **The diagnosis — Robert Palmer, Bad Case of Loving You (Doctor, Doctor)**: the comic
   opener — "doctor, doctor, gimme the news."
2. **The incision — Cat Stevens, The First Cut Is the Deepest**: the gag only a surgery
   playlist gets to make.
3. **Going under — Pink Floyd, Comfortably Numb**: anesthesia, half wink half sincere —
   "just a little pinprick."
4. **Waking up — The Beatles, Here Comes the Sun**: relief; it's over.
5. **Flat on his back — The Band, The Weight**: "take a load off" — doctor's orders.
6. **Leaning on people — Bill Withers, Lean on Me**: the sincere heart of the album.
7. **First steps — Katrina & The Waves, Walking on Sunshine**: pun + pure joy.
8. **Rehab montage — Kanye West, Stronger**: "that that don't kill me…"
9. **Standing tall — Elton John, I'm Still Standing**: the pun payoff.
10. **Back in action — AC/DC, Back in Black**: the triumphant closer.

**Seams:** the two comic openers ride the same bar-band rock energy before Floyd slows it
down; the middle sag (Beatles → Band → Withers) is the gentle convalescent stretch; then
energy climbs monotonically from Katrina & The Waves through AC/DC — a recovery-shaped arc.

**Verify:** 10/10 passed `search_verify`, 0 misses — every one resolved to the canonical
album version (Abbey Road, The Wall, Big Pink, Still Bill, Graduation…).

**Cover:** a winding road climbing out of a dark indigo valley into golden sunrise —
left-to-right narrative-journey composition, impasto oil, no text. Seed 2607.

**Possible tweaks:** it's private under your account — share the link, or make it public
in the app (client-only toggle) so he can follow it. Easy swaps if a chapter doesn't land:
"Fix You" (Coldplay) for chapter 6, "Ain't No Mountain High Enough" as an alternate closer.

---

## 🤖 Back in rotation — forgotten favorites
**Link:** https://open.spotify.com/playlist/6WpUgwby2tB6NUfVzOcv0S
**Built:** 2026-07-16 · **Recipe:** 29 — Forgotten-favorites revival (deep history) · **13 tracks**

**Why these:** First playlist seeded from the GDPR extended streaming history (2015→2026,
~44k real plays) rather than the API's shallow windows. The new `history-snapshot` surfaced
**forgotten favorites** — artists with ≥40 lifetime plays but zero plays in 2025–26 — with
real peak years and real per-track counts. Every track here is *your own* most-played song
by that artist, from the year you wore it out. Filtered out: Bruce Brus (white noise) and
Christophe Beck (Frozen score) — household plays, not taste.

**The revivals, per track** (lifetime plays · peak year):
- **The Teskey Brothers — Crying Shame** (26 · 2022): the Aussie soul lane, opener.
- **Sister Sparrow — Mama Knows** (41 · 2021): brass-funk stomp.
- **Amy Winehouse — Back To Black** (17 · 2021): 162 lifetime plays across the catalog.
- **Earl St. Clair — Is It Real** (9 · 2021): one-era soul-rock voice, gone since 2021.
- **Nico Segal — Pass the Vibes** (19 · 2019): the Donnie Trumpet sunshine cut.
- **Big Grams — Fell In the Sun** (25 · 2021): Big Boi × Phantogram, the hip-hop pivot.
- **Action Bronson — Baby Blue** (51 · 2019): your single most-played forgotten track.
- **UGK — Int'l Players Anthem** (60 · 2022): the Outkast tie-in classic.
- **OK Go — Get Over It** (41 · 2019): power-pop jolt.
- **Robyn — Dancing On My Own** (40 · 2022): the dance-floor cry, energy peak.
- **Bruce Springsteen — I'm On Fire** (13 · 2021): the comedown turn.
- **Gillian Welch — Everything Is Free** (4 · 2020): quiet roots landing.
- **Old Crow Medicine Show — Wagon Wheel** (15 · 2024): the singalong send-off.

**Structure:** soul block up front (Teskey → Sparrow → Winehouse → St. Clair), the trumpet
bridge into a hip-hop stretch (Segal → Big Grams → Bronson → UGK), a pop peak (OK Go →
Robyn), then the Springsteen comedown into a roots landing (Welch → Wagon Wheel).

**Verify:** 13/13 passed `search_verify`, 0 misses (Winehouse and Welch resolved to newer
canonical URIs than the historical play events — verified ones used).

**Cover:** a dusty crate of vinyl in a dim attic, one sunbeam waking the records in gold —
warm amber/gold against deep indigo shadow, impasto oil, no text. Seed 2207.

**Possible tweaks:** re-runnable — the forgotten list recomputes as taste drifts, and the
ledger keeps editions from repeating. The deeper catalogs flagged here (Teskey Brothers,
Big Grams, Earl St. Clair's lone album) are natural follow-up dives. Threshold knobs live
in `streaming_history.py` (`FORGOTTEN_MIN_PLAYS`, `FORGOTTEN_QUIET_YEARS`).

---

## 🤖 New lanes — Jul 2026
**Link:** https://open.spotify.com/playlist/4MxBBqBRZ3OHomNAOr1Te9
**Built:** 2026-07-16 · **Recipe:** 21 — New-release radar · **11 tracks**

**Why these:** First run of the recipe pinned to *now* — a personal Release Radar reasoned
from your lanes instead of a black box. A 26-artist watchlist (16 owned cores + 10 Last.fm-
adjacent laterals) was swept against Spotify's artist-album feeds; 12 had dropped something
inside the 6-month window (since ~Jan 16). One strongest cut per artist, release dates
verified from the API, not from memory — post-cutoff releases are exactly what a session
can't know. Notably quiet: Childers, Isbell, Sturgill, Avetts, Rateliff, Zach Bryan.

**The fresh drops, per track:**
- **Billy Strings — Burn the Other End** (single, Jun 30): adjacent bluegrass flagship, opener.
- **Sierra Hull — Feelin' Good Again** (single, Jun 26): the mandolinist from your recent plays.
- **Molly Tuttle — My Side of the Mountain** (single, Apr 23): adjacent flatpicking star.
- **Charley Crockett — The Hallelujah Trail** (from *Clovis*, Jul 3 — his *second* album of 2026
  after April's *Age of the Ram*).
- **Marcus King — Honky Tonk Hell** (from the double LP *Darling Blue / No Room For Blue*, May 1).
- **The Red Clay Strays — Demons In Your Choir** (lead single + opener of *Grateful*, Jun 5).
- **Shakey Graves — Time Flies** (from *Fondness, Etc.*, May 15).
- **Margo Price — Deportee (Plane Wreck At Los Gatos)** (from *Days Of Unrest*, Jul 3): the Woody
  Guthrie song, feat. Joan Baez & Memphis Mariachi.
- **Waxahatchee — Six O'Clock News** (single, Mar 24): adjacent Americana-indie lane.
- **Brandi Carlile — Life On The Run** (single, May 22).
- **Gregory Alan Isakov — Fade Into You** (single, Apr 16): the Mazzy Star song, dreamy closer.

**Structure:** bluegrass barn-burners up front (Strings → Hull → Tuttle), through the honky-tonk
/ southern-soul middle (Crockett → King → Red Clay Strays), then the songwriter back half
(Shakey → Margo → Waxahatchee → Brandi) landing on Isakov's hushed "Fade Into You."

**Verify:** all 11 passed `search_verify`, 0 misses; every release date pulled from the API
inside the Jan–Jul 2026 window.

**Cover:** green shoots along a country fence line at first light, sun rays sweeping the sky
like a radar beam — warm amber/gold with fresh spring green, impasto oil, no text. Seed 2126.

**Possible tweaks:** dated name makes this a series — re-run monthly and the ledger keeps
each edition from repeating picks. Deep-dive candidates for future sessions: the two 2026
Crockett albums, the Marcus King double LP, and Red Clay Strays' *Grateful* in full.

---

## 🤖 Rediscovery — the 2010 indie-pop bloom
**Link:** https://open.spotify.com/playlist/2UEAFzIRFcH2TCdfHGtwii
**Built:** 2026-07-15 · **Recipe:** 20 — Rediscovery (abandoned-lane revival) · **18 tracks**

**Why these:** First playlist seeded from the *historical* layer — an old Windows iTunes
library (`data/itunes_history.json`, merged from 2013 + 2014 snapshots), a play-count-weighted
record of late-2000s→2014 listening that Spotify's API can't reconstruct. The library showed a whole **abandoned lane**:
the 2010–2012 synth-and-festival indie-pop moment — Passion Pit ("Sleepyhead" was your #1 track,
127 plays), MGMT (384 plays), Foster the People, The Temper Trap, Edward Sharpe — none of which
survive in your current Americana-narrowed taste. The move: reopen that lane. A few genuine
drifted-favorite **anchors** for the nostalgia hook, extended with era-neighbors you never dug
into (Last.fm-seeded off the anchors, filtered against both current `known_artists` and the
discovery ledger, so every new artist is genuinely new).

**The anchors (yours, drifted):** Passion Pit — Sleepyhead · MGMT — Electric Feel ·
Foster the People — Helena Beat · The Temper Trap — Sweet Disposition.

**The new-to-you neighbors (14):** STRFKR — Julius · Two Door Cinema Club — What You Know ·
Miike Snow — Animal · Cut Copy — Lights & Music · Capital Cities — Safe and Sound ·
Matt & Kim — Daylight · Grouplove — Colours · Young the Giant — Cough Syrup ·
Walk the Moon — Anna Sun · Saint Motel — My Type · Atlas Genius — Trojans ·
The Naked and Famous — Young Blood · Ra Ra Riot — Boy · Electric Guest — This Head I Hold.

**Structure — nostalgia into discovery:** open on the strongest anchor (Sleepyhead) to hook the
memory, then alternate a known anchor with a cluster of new neighbors so the familiar keeps
vouching for the unfamiliar. Energy builds through the synth-pop middle (Capital Cities →
Grouplove → Cough Syrup → Anna Sun → My Type) and lands soft on The Temper Trap's soaring
"Sweet Disposition" — the anchor that feels most like an ending.

**Verify:** all 18 passed `search_verify`, 0 misses.

**Cover:** a winding path leading to a glowing outdoor festival stage under strings of warm
bulbs, neon-blue/violet dusk with a warm center-glow — the "discovery ladder" composition
(a path radiating out from a warm, remembered center), impasto oil, no text. Seed 20100.

**Possible tweaks:** a second historical playlist could reopen the *other* abandoned lane —
the mashup / party-DJ streak (Girl Talk 711 plays, Super Mash Bros., Pretty Lights, RJD2,
3LAU), though that lane is thin on Spotify (Girl Talk/Super Mash Bros. aren't fully available).
Or a blue-eyed-soul revival off the Amy Winehouse / Cee-Lo / Aloe Blacc thread.

---

## 🤖 Far cry — the anti-bubble
**Link:** https://open.spotify.com/playlist/4Mu3S92nGdiWGGIqP72Qpm
**Built:** 2026-07-15 · **Recipe:** 19 — Far cry (deliberate anti-bubble) · **11 tracks**

**Why these:** The anti-recipe. Instead of stepping one scene over (Recipes 6/7), this aims
for the parts of the map your taste dump *never* touches — non-Western scales, ritual/choral
traditions, languages you don't listen in. The discipline: "far" must stay *defensible*, so
every pick carries one real handhold into your Americana/roots/soul/hip-hop world. The ledger
already covered a lot of lateral ground (French touch, reggae, Latin, K-hip-hop, city-pop-
adjacent Bobby Caldwell), so these are chosen to be far from *both* the library and the ledger.

**The reach + handhold, per track:**
- **Mariya Takeuchi — Plastic Love** (Japanese city pop): the easiest door in — pure funk/disco/
  Stevie DNA, just in Japanese.
- **Mulatu Astatke — Yekermo Sew** (Ethio-jazz): you already own **The Budos Band**, literal
  Ethio-soul disciples; this is the source.
- **Innov Gnawa — Toura Toura** (Moroccan Gnawa trance): hypnotic bass-ostinato groove = jam/funk
  repetition.
- **Mdou Moctar — Afrique Victime** (Tuareg desert blues): it's the *blues* — hypnotic electric
  guitar (Gary Clark Jr., Kingfish, Taj Mahal).
- **The HU — Yuve Yuve Yu** (Mongolian folk-metal): throat singing + gallop, rock-backed — the
  energy peak.
- **Huun-Huur-Tu — Orphan's Lament** (Tuvan throat singing): acoustic string-drone + horse-gait
  rhythm = bluegrass drive (Grisman / "Tom Bombadil").
- **Ravi Shankar — Raga Jogeshwari: Alap** (Hindustani raga): long-form improvisational unspooling
  = jam-band exploration (Trey, Grisman).
- **Nusrat Fateh Ali Khan — Mustt Mustt** (Qawwali): ecstatic call-and-response vocal build =
  soul-revival fervor (Rateliff, St. Paul & The Broken Bones).
- **Wardruna — Helvegen** (Nordic ritual folk): folk at the root — drums, drone, nature, harmony.
- **Le Mystère des Voix Bulgares — Kalimankou Denkou** (Bulgarian choral): close vocal harmony
  (Secret Sisters, CSNY, Punch Brothers).
- **Mariza — Ó Gente da Minha Terra** (Portuguese fado): solo lament + guitar storytelling =
  Townes / outlaw ballad.

**Structure — an outward-and-back arc:** groove entry (city pop → Ethio-jazz → Gnawa) → energy
peak (desert blues → Mongolian gallop) → meditative deep middle (Tuvan drone → Hindustani raga)
→ ecstatic climb (Qawwali) → ritual/choral cool-down (Wardruna → Bulgarian choir) → intimate fado
lament to bring it home to *song*.

**Verify:** all 11 passed `search_verify`, 0 misses; cover-prone picks (Plastic Love, the Bulgarian
choir, Ravi Shankar) confirmed authentic via `verify_detail` — no karaoke/covers.

**Cover:** a warm campfire glow in the foreground dissolving into cold distant mountains and a
starlit horizon — the "home cluster left far behind, cool unknown ahead" made literal (impasto
oil, no text).

**Possible tweaks:** push even further out (Carnatic vocal, Tenores di Bitti Sardinian polyphony,
harsh noise, gamelan) at the cost of thinner handholds; or split into two shorter sets — a
"groove-forward far" and a "vocal/ritual far."

---

## 🤖 Neon Disco — house & lofi
**Link:** https://open.spotify.com/playlist/4inZqjEH4MPU7nK7iQBEB0
**Built:** 2026-07-14 · **Recipe:** house/nu-disco energy arc (Last.fm adjacency) · **23 tracks**

**Why these:** Pulled the electronic thread running quietly under a mostly
Americana/hip-hop library — Daft Punk, ODESZA, Chromeo, Breakbot, Alan Braxe,
Röisín Murphy — and used Last.fm adjacency to grow it into a full **French-touch /
nu-disco / house** set. Fulfills the ask: fun-beat house with lofi/downtempo breathers.
A few grounding anchors already known (Cassius, DJ Mehdi, Braxe + Falcon); the bulk is
genuinely new to the library.

**Structure — energy arc:** dancefloor front, sunset comedown back.
- *Fun-beat front half:* Chromeo → Breakbot → Tuxedo → Franc Moody → Miami Horror →
  Cut Copy → Holy Ghost! → Justice → SebastiAn → Cassius → Gaspard Augé → Braxe + Falcon
  → DJ Mehdi → The Paradise → Yuksek → Myd → Flight Facilities.
- *Lofi wind-down:* Poolside (×2) → Parra for Cuva → Lane 8 → Tourist → Tycho.

**Cover:** neon-dusk dancefloor easing to violet twilight (energy-arc composition), seed 704.

**Possible tweaks:** lean harder into four-on-the-floor house, stretch toward lofi
hip-hop beats, or add a peak-time French-touch banger block.

---

> **Backlog note:** the entries below were reconstructed on 2026-07-14 from the machine
> ledger (`data/discovery_log.jsonl`) and the live playlist descriptions on Spotify.
> They predate the notes journal, so the "why" is inferred rather than captured live —
> accurate on tracks and angle, lighter on the in-the-moment reasoning.

---

## 🤖 Miles' children — a jazz family tree
**Link:** https://open.spotify.com/playlist/0Ebv1IHPv67sB52LbllFVc
**Built:** 2026-06-29 · **Recipe:** sideman/lineage trail · **12 tracks**

**Why these:** A jazz playlist built as a genealogy rather than a mood — start at Miles
Davis and branch out by *who played in his bands*, feeding your Keith Jarrett / modal-jazz
leaning. Every pick is one hop from Miles.

**Structure — lineage tree:** the Miles alumni first (Coltrane, Cannonball, Bill Evans,
Wayne Shorter, Herbie Hancock, Tony Williams), then the fusion empires those sidemen went
on to build — Weather Report, Return to Forever, Mahavishnu Orchestra — closing on the
solo-piano vastness of Jarrett's *Köln Concert*. One sideman, one new world.

## 🤖 Wheels Up: 11 Hours to Greece
**Link:** https://open.spotify.com/playlist/4Zjo3ig17ngBz8qIjrZSpc
**Built:** 2026-06-27 · **Recipe:** occasion / energy arc · **49 tracks** (19 new artists logged)

**Why these:** Purpose-built for a specific occasion — an 11-hour flight to Greece — so
the sequencing *is* the point. Anchored in your soul/roots/Americana core, then drifting
geographically toward the destination.

**Structure — a full travel arc:** soul/roots takeoff (St. Paul & The Broken Bones,
Vulfpeck) → Americana cruising → indie-folk daydream → a hip-hop stretch (Anderson .Paak,
Phonte) → funk-soul groove (Curtis Mayfield, Charles Bradley) → sunshine reggae (Desmond
Dekker) → a Mediterranean/Greek approach (Vangelis, Theodorakis, Manu Chao, Gipsy Kings)
→ quiet jazz & folk (Iron & Wine, Novo Amor) for the descent. Yiamas.

## 🤖 Samples & Sources: Hip-Hop DNA
**Link:** https://open.spotify.com/playlist/1FOMDGuAHWPGHOomAur4gP
**Built:** 2026-06-24 · **Recipe:** sample lineage (source→song pairs) · **16 tracks**

**Why these:** Feeds the hip-hop half of your taste by revealing where it came from —
eight classics paired with the record each one sampled, **source first**. An ear-training
exercise disguised as a playlist.

**Structure — paired A→B (source then song):** Lou Reed→Tribe, Mtume→Biggie, Chaka
Khan→Kanye, Daft Punk→Kanye ("Stronger"), Ahmad Jamal→Nas, Isley Brothers→Kendrick,
Bobby Caldwell→Common, Joe Cocker→2Pac. Play it in order and you hear the seam each time.

## 🤖 Outlaw Country: A History
**Link:** https://open.spotify.com/playlist/1ZDa4xRhLvte7IMJJrCpxV
**Built:** 2026-06-24 · **Recipe:** genre chronology · **19 tracks**

**Why these:** Dead center of your taste (Childers, Sturgill, Cody Jinks, Colter Wall) —
so instead of just picking favorites, this traces the whole lineage of outlaw country as
a timeline, so the deep roots explain the modern artists you already love.

**Structure — chronological:** Bakersfield roots (Buck Owens, Haggard) → the '70s founders
(Waylon, Willie, Kristofferson, Billy Joe Shaver) → the Highwaymen-era peak → '80s–90s
torchbearers (Steve Earle, Dwight Yoakam) → the modern revival (Stapleton, Sturgill,
Colter Wall, Childers). A straight line from Bakersfield to today.

## 🤖 Deep cuts — the songs you skipped to
**Link:** https://open.spotify.com/playlist/0JkCnWdBNRUYxf59NEMEPQ
**Built:** ~2026-06-23 · **Recipe:** deep cuts (anti-hits) · **21 tracks**

**Why these:** No new artists at all — the twist is *depth*. Buried album tracks from
artists already dead-center in your library, deliberately avoiding the singles. The songs
you'd hit "next" to get to.

**Structure — by artist cluster:** Childers, Isbell, Sturgill, the Avetts, Stevie Wonder's
*Songs in the Key of Life* (three cuts), Outkast's *Aquemini*, Brandi Carlile, and Rateliff.
Album deep-enders, live takes, and the tracks between the hits.

## 🤖 Alt rock around the world
**Link:** https://open.spotify.com/playlist/3RoWXoQDURWt3PhnbkBKhr
**Built:** 2026-06-23 · **Recipe:** genre ladder, global (region shift) · **15 tracks**

**Why these:** A deliberate stretch — alternative rock from 15 different countries, one
defining act each, **none already in your library**. Pure discovery, using the genre you
know as the passport.

**Structure — one country per track:** Fontaines D.C. (IE), The Hives (SE), Måneskin (IT),
Tame Impala (AU), Metric (CA), Phoenix (FR), Asian Kung-Fu Generation (JP), Hyukoh (KR),
Café Tacvba (MX), Soda Stereo (AR), Os Mutantes (BR), Vetusta Morla (ES), Sigur Rós (IS),
Mogwai (UK). A passport through the global scene.

## 🤖 Worldwide Bars — global hip-hop
**Link:** https://open.spotify.com/playlist/6uJ4Q8b6jjYjH3uYCemJ6d
**Built:** 2026-06-23 · **Recipe:** genre ladder, global (region shift) · **16 tracks**

**Why these:** The hip-hop companion to *Alt rock around the world* — rap from 14 countries,
extending your Kendrick/Outkast/Tribe axis outward across languages and scenes.

**Structure — one country per track:** Little Simz & Loyle Carner (UK), Sampa the Great (AU),
Stogie T (ZA), DIVINE (IN), Awich (JP), Epik High (KR), Oxxxymiron (RU), MC Solaar (FR),
Ghali (IT), C. Tangana (ES), Ana Tijoux (CL), Criolo (BR), Orishas (CU), Daara J Family (SN).
One verse, one passport stamp at a time.

## 🤖 Reggae Roots: Covers & Originals
**Link:** https://open.spotify.com/playlist/0z18B89muuuHVRniFtpEWc
**Built:** 2026-06-21 · **Recipe:** cross-version pairs (bridge) · **22 tracks**

**Why these:** An on-ramp into roots reggae *through songs you already know* — each reggae
cut is set next to its "other life" as a pop/rock hit, so the familiar version pulls you
into the original.

**Structure — paired versions:** Marley vs Clapton ("I Shot the Sheriff"), the Paragons vs
Blondie ("The Tide Is High"), Toots vs the Clash ("Pressure Drop"), the Melodians vs Boney M.
("Rivers of Babylon"), plus "Red Red Wine" (Diamond/UB40) and more. Reggae is the thread
between every pair.

## 🤖 Lukas Nelson → The Killers → Taj Mahal
**Link:** https://open.spotify.com/playlist/6BHSYpbI6C9NvzxG3ejFuW
**Built:** ~2026-06-19 · **Recipe:** Morph (A→B→C) · **20 tracks**

**Why these:** A three-stop Morph across worlds you'd never think to connect — Americana
roots, anthemic indie rock, and delta blues — with each track a stepping stone so the
seams don't show.

**Structure — A→B→C journey:** Lukas Nelson's Americana (Marcus King, Tedeschi Trucks,
Gov't Mule, Blackberry Smoke) → a Tom Petty / Arcade Fire / War on Drugs hinge into
anthemic indie rock (Kings of Leon, The Killers, The National) → guitar-forward crossover
(Black Keys, Jack White, Gary Clark Jr.) → classic blues (Robert Cray, Bonnie Raitt,
Keb' Mo', Buddy Guy) landing on Taj Mahal. You never feel the jump.

## 🤖 Sparkle Pop Party
**Link:** https://open.spotify.com/playlist/5PQgQHV3kwk3U9LGfwsgJ4
**Built:** ~2026-06-16 · **Recipe:** occasion (for a specific listener) · **20 tracks**

**Why these:** Off-taste on purpose — built for a young *KPop Demon Hunters* fan, not your
own profile. Bright, bouncy, sing-along, and all clean.

**Structure — bubbly K-pop meets clean pop hooks:** NewJeans, TWICE, aespa, ITZY, LE
SSERAFIM, Red Velvet on the K-pop side; Chappell Roan, Katy Perry, Dua Lipa, Taylor Swift,
Sabrina Carpenter, Carly Rae Jepsen on the big-hook pop side. All upbeat, all family-safe.

## 🤖 Dinnertime Bossa — warm & easy
**Link:** https://open.spotify.com/playlist/4VXADXu7rzPG56fzanpXbU
**Built:** ~2026-06-16 · **Recipe:** occasion / mood set · **20 tracks**

**Why these:** A single-mood set for family dinners on shuffle — warm, mostly-instrumental
bossa nova and cool jazz that sits in the background without demanding attention.

**Structure — one immersive mood:** Jobim, Stan Getz & João Gilberto, Wes Montgomery, Bill
Evans, Cal Tjader, Baden Powell, João Donato, George Benson. No sequencing arc by design —
it's built to shuffle.

## 🤖 Songs you forgot you loved
**Link:** https://open.spotify.com/playlist/3VZmLrJfH8FVzct6aX8kq8
**Built:** ~2026-06-16 · **Recipe:** time machine (long-term vs. recent) · **16 tracks**

**Why these:** Mines the gap between your *long-term* favorites and your *recent* rotation —
artists that rank high all-time but have gone quiet lately. All familiar, none new; the
pleasure is rediscovery.

**Structure — cross-genre reunion:** Chappell Roan, The Shins, Future Islands, M83, Bear's
Den, Lake Street Dive, Paul Cauthen, the Stringdusters, The Mountain Goats, Greta Van Fleet.
Stuff you forgot you loved.

## 🤖 Jazz, your way
**Link:** https://open.spotify.com/playlist/0z4qdLplaGAalBa0YF85jx
**Built:** 2026-06-15 · **Recipe:** occasion / genre in the user's style · **15 tracks**

**Why these:** A personal jazz set anchored on your specific leanings — Keith Jarrett,
Christmas-jazz, Bing Crosby — rather than a generic "jazz 101." Warm and vocal-forward,
with a bridge back to your hip-hop side.

**Structure — mood clusters:** warm piano (Evans, Brubeck, Monk) → vocal standards (Chet
Baker, Nat Cole, Ella, Nina) → bossa & soul-jazz (Getz, Cannonball) → a jazz-rap bridge
(A Tribe Called Quest, Robert Glasper) linking to your Outkast/Kendrick side.

## 🤖 Daft Punk → Outkast (a bridge)
**Link:** https://open.spotify.com/playlist/5Eg84FoPynQDLzx7Gib1u9
**Built:** 2026-06-15 · **Recipe:** Bridge (A↔B) · **11 tracks**

**Why these:** A guided segue between two things you love — French house and Atlanta
hip-hop — with funk as the connective tissue. The classic Bridge recipe: start at A,
end at B, make every step feel inevitable.

**Structure — A→B segue:** French house (Stardust, Breakbot, Chromeo) → disco DNA
(Jamiroquai, Chic's "Good Times" — the bassline that birthed hip-hop) → funk-rock
crossover (N.E.R.D, Gnarls Barkley) → Atlanta hip-hop (The Roots, Big Boi). Funk is the
throughline the whole way across.

## 🤖 Roots & Hollers — library dig
**Link:** https://open.spotify.com/playlist/7Cm8sdHTDtobUBYrnFhbjW
**Built:** 2026-06-14 · **Recipe:** library archaeologist · **25 tracks**

**Why these:** Not discovery — excavation. A dig through your *own saved tracks* to pull the
Americana / roots-revival thread into one place. Everything here is already in your library;
the value is the curation.

**Structure — the roots thread:** the TurtleDuhks, the Avetts (four from *Emotionalism*),
Childers live cuts, Sturgill's *A Sailor's Guide*, Rateliff, Lake Street Dive, the Wood
Brothers, Watchhouse, the Steeldrivers. A cross-section of your roots collection.

## 🤖 Discovery Ladder — 2026-06-14
**Link:** https://open.spotify.com/playlist/2XvfNUHbB9Ty3djjGIIqi8
**Built:** 2026-06-14 · **Recipe:** Discovery ladder (the core recipe) · **9 tracks**

**Why these:** The canonical recipe — start at the center of your taste and walk outward in
rungs, each pick one measured step further out than the last.

**Structure — center → stretch → left-field:** center (Common, Punch Brothers, Colter Wall)
→ one-axis stretches (Chris Thile & Brad Mehldau, Khruangbin, Shakey Graves) → left-field
reaches still defensible from what you love (Robert Glasper, BADBADNOTGOOD, and Fela Kuti as
the far edge).

## 🤖 Lateral roots — Last.fm ladder (Jun 2026)
**Link:** https://open.spotify.com/playlist/64y4IEXrNF8ku0Y5UbtwIx
**Built:** 2026-06-14 · **Recipe:** Last.fm-seeded lateral ladder (Recipe 6) · **10 tracks**

**Why these:** Uses Last.fm crowd-similarity to restore the "related artists" signal Spotify
killed. Seeded from Isbell / Avett / Sturgill / Carlile, filtered to **10 artists new to your
taste**, then walked center → left-field.

**Structure — center → left-field:** Amanda Shires, Justin Townes Earle, Sarah Jarosz, the
Milk Carton Kids (near-in) → Ray LaMontagne, John Moreland, Courtney Marie Andrews → the
Carolina Chocolate Drops and Blitzen Trapper at the edge.

## 🤖 Lateral hip-hop — Last.fm ladder (Jun 2026)
**Link:** https://open.spotify.com/playlist/75pWaypKhFCUPo6zh0Ko6l
**Built:** 2026-06-14 · **Recipe:** Last.fm-seeded lateral ladder (Recipe 6) · **10 tracks**

**Why these:** The hip-hop twin of the roots ladder — seeded from Outkast / Kendrick /
Eminem / Gambino, steered toward your lyric-forward + soul + live-energy lean, with the
left-field rung bridging into your soul & jazz clusters.

**Structure — center → bridge-out:** The Roots (w/ Badu & Eve), Common, Black Star
(lyric-forward core) → Freddie Gibbs, JID, Denzel Curry, Vince Staples → Anderson .Paak,
Smino, and Glasper's "Afro Blue" bridging into jazz.

## 🤖 Blacktop rabbit hole
**Link:** https://open.spotify.com/playlist/66n6yXVSKD1uVxFavWWkxo
**Built:** 2026-06-14 · **Recipe:** single-song rabbit hole (lineage + contemporaries) · **5 tracks**

**Why these:** A tight dig off one song — Colter Wall's "Sleeping on the Blacktop" — tracing
both its Western/outlaw lineage and its modern peers. Small and focused by design.

**Structure — lineage + contemporaries:** the forebears (Townes Van Zandt, Marty Robbins,
Blaze Foley) alongside present-day kin (Charley Crockett, Ian Noe).
