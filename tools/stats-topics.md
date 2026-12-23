# Daily stats reel: topic plan (owner topics first, updated 2026-11-09)

How a daily run uses this file:
- Take the FIRST topic below whose slug is not already in `tools/stats-log.csv`.
- Exception: if something big is trending in India today and fits a stats reel (match result, record, festival sale, budget), you may do that instead. Log it and leave the planned topic for the next day.
- Never use the same category two days in a row (check the last line of the log). If needed, skip to the next topic with a different category.
- Circle icons: India topics use the illustrated India icon pack (img:NAME, see tools/README.md); cricket/world topics use drawn flags (flag:CODE) for players, teams and countries. No photos or faces of people, no logos (real-looking photos of places and things are fine, see REAL-PHOTO BADGES). Names of public figures or film titles in text are fine.
- Every number must come from sources found that day. If good data can't be found, skip to the next topic.
- THEME: set the spec `theme` from the category: cricket -> cricket; sports -> sports; bollywood-box-office -> bollywood; money-then-vs-now, money-india, money-world -> money; youtube-internet -> tech; science-fun, world-records -> space (or geo for nature/mountains/rivers); india-states, india-geo -> geo; india-cities -> city; world-vs-india -> world. social-media, youtube-internet, gaming -> tech; bollywood-stars -> bollywood; history -> world. The theme brings the matching background and music.
- Owner's topic list (added 2026-11-09) is at the top in priority order. Owner rule: ranking lists are always the TOP 10 only (10 pillars, shown #10 up to #1), never top 50 or top 100.
- Owner-approved: neutral history topics such as PM tenure are allowed (numbers and names only, no party names, no opinions). Tragedies and disasters are never stats-reel topics.
- REAL-PHOTO BADGES (owner wants real-looking pictures wherever possible): if assets/icons has a `ph_<name>.png` badge for an item, use it (`img:ph_<name>`) instead of the drawn icon. Available now: Indian states (ph_uttarpradesh, ph_maharashtra, ph_bihar, ph_westbengal, ph_madhyapradesh, ph_tamilnadu, ph_rajasthan, ph_karnataka, ph_gujarat, ph_andhrapradesh, ph_odisha, ph_telangana, ph_kerala, ph_chhattisgarh, ph_delhi, ph_himachal, ph_goa, ph_mizoram); gold (ph_gold_1960, ph_gold_1970, ph_gold_1990, ph_gold_2000, ph_gold_2010, ph_gold_2026, ph_gold_bars, ph_gold_bridal, ph_gold_coins, ph_gold_scale; for 1950 use ph_gold_coins, for 1980 use ph_gold_bars); everyday prices (ph_milk, ph_chai, ph_samosa, ph_petrol, ph_lpg, ph_cinema_ticket, ph_bus, ph_bread, ph_rice, ph_onion, ph_auto, ph_gold_ring); statues (ph_statue_unity, ph_statue_spring_temple, ph_statue_laykyun, ph_statue_ushiku, ph_statue_liberty, ph_statue_motherland, ph_statue_christ, ph_statue_guanyin_nanshan, ph_statue_great_buddha_thailand, ph_statue_african_renaissance; no photo badge for Statue of Equality or Peter the Great, use glyph or flag); professions (ph_job_software, ph_job_doctor, ph_job_teacher, ph_job_police, ph_job_delivery, ph_job_ca, ph_job_pilot, ph_job_nurse, ph_job_construction, ph_job_bank, ph_job_farmer, ph_job_chef); rivers (ph_river_ganga, _godavari, _krishna, _yamuna, _narmada, _brahmaputra, _indus, _mahanadi, _kaveri, _tapi, _sutlej, _chambal); phones (ph_phone_keypad, _early_touch, _3g, _android, _video_call, _qr, _5g, _family, _shop, _student, _concert, _charging); animals (ph_animal_falcon, _cheetah, _eagle, _sailfish, _pronghorn, _blackbuck, _lion, _horse, _greyhound, _ostrich, _kangaroo, _hare); city night scenes (ph_mumbai_tower_sealink, ph_mumbai_marine_drive, ph_kolkata_tower_howrah, ph_twin_towers_night, ph_office_towers_night). Tallest-buildings reel: these are NOT the real named towers, so do not put them on a named building; use them only for a city (Mumbai, Kolkata) or keep drawn icons; space (ph_space_pslv_launch, _gslv_pad, _moon_lander, _moon_rover, _mars_orbiter, _sun_mission, _satellite, _mission_control, _launch_pad_night, _splashdown, _earth, _stage_separation; ISRO missions: Chandrayaan -> moon_lander/moon_rover, Mangalyaan -> mars_orbiter, Aditya-L1 -> sun_mission, Gaganyaan -> splashdown); cities (ph_city_mumbai, _delhi, _bengaluru, _hyderabad, _ahmedabad, _kolkata, _pune, _jaipur, _lucknow, _kanpur; Chennai -> ph_tamilnadu, Surat -> ph_gujarat or drawn icon); cinema (ph_cinema_1970s_hall, _queue, _balcony, _multiplex, _recliners, _popcorn, _3d_glasses, _ticket_stub, _qr_ticket, _projector, _screen); mountains (ph_mountain_everest, ph_mountain_k2, ph_mountain_kangchenjunga; ph_mountain_sunset is generic, never for a named peak; other peaks keep drawn icons); trains (ph_train_shanghai_maglev, _fuxing, _shinkansen, _tgv, _ice, _frecciarossa, _ave, _ktx, _vande_bharat, _rajdhani, _gatimaan, _bullet_construction); airports (ph_airport_mumbai, ph_airport_bengaluru, ph_airport_kochi; generic ph_airport_terminal, ph_airport_takeoff, ph_airport_crowd only for unnamed use; other airports keep drawn icons or the city badge); bridges (ph_bridge_atal_setu, _bhupen_hazarika, _bandra_worli, _bogibeel, _vembanad, _chenab, _pamban, _howrah, _dibang, _signature; Mahatma Gandhi Setu and Vikramshila Setu keep drawn icons). For a state with no ph_ badge, use the illustrated pack icon. See tools/real-photo-sheets.md.
- YouTube channels, games and brands: no logos; use glyph:XX initials (or a flag for a person's country).
- When the list runs out, add 30 new topics in the same style (same categories, new ideas) and commit the file.

| # | slug | category | topic (low to high, 6-10 items) | theme (background + music) |
|---|------|----------|---------------------------------|-------|
| 0 | odi-most-centuries | cricket | Most ODI centuries (all-time) — DONE 2026-11-10 | cricket |
| 1 | ronaldo-fastest-1m-subs | youtube-internet | Fastest YouTube channels to 1 million subscribers (hours/days; Cristiano Ronaldo's UR channel at the top). Icons: glyph initials, no logos | tech |
| 2 | richest-ipl-players | cricket | Top 10: Highest-paid IPL players, latest season (₹ crore per season). Flags for players | cricket |
| 3 | gold-price-1950-2026 | money-then-vs-now | Gold price per 10 g in India, 1950 to 2026 (one pillar per decade + 2026) | money |
| 4 | most-followed-instagram-world | social-media | Top 10: Most-followed Instagram accounts in the world (crore followers). Flags for people, glyph for brands | tech |
| 5 | most-expensive-weddings | money-world | Most expensive weddings ever (est. cost ₹ crore; Ambani wedding at the top). Label all costs (est.) | money |
| 6 | cricket-jersey-numbers | cricket | Famous jersey numbers of cricket legends (pillar = the number, low to high; name + fun fact on pedestal). Flags | cricket |
| 7 | most-subscribed-youtube-world | youtube-internet | Top 10: Most-subscribed YouTube channels in the world (crore subscribers). Glyph initials, no logos | tech |
| 8 | richest-indians-2026 | money-india | Top 10: Richest Indians, latest list (net worth $ billion / ₹ lakh crore) | money |
| 9 | indian-actresses-instagram | bollywood-stars | Top 10: Most-followed Indian actresses on Instagram (crore followers). Glyph initials, no photos | bollywood |
| 10 | most-played-games | gaming | Top 10: Most-played video games right now (monthly players, crore). Glyph initials, no logos | tech |
| 11 | cricketers-instagram-followers | cricket | Top 10: Cricketers with the most Instagram followers (crore). Flags | cricket |
| 12 | years-since-independence | history | How old is your country? Years since independence: India vs other countries (flags) | world |
| 13 | fastest-to-100m-subs | youtube-internet | Fastest YouTube channels to 100 million subscribers (years). Glyph initials | tech |
| 14 | bollywood-top-grossers-2025 | bollywood-box-office | Highest-grossing Hindi films of 2025 (₹ crore worldwide) | bollywood |
| 15 | indian-gaming-channels | gaming | Top 10: Most-subscribed Indian gaming YouTube channels (lakh subscribers). Glyph initials | tech |
| 16 | most-followed-indians-instagram | social-media | Top 10: Most-followed Indians on Instagram (crore followers). Glyph initials | tech |
| 17 | longest-serving-indian-pms | history | Longest-serving Prime Ministers of India (years in office). Neutral facts only: names + years, no party names, no opinions | world |
| 18 | richest-bollywood-actors | bollywood-stars | Top 10: Richest Bollywood actors (est. net worth ₹ crore) | bollywood |
| 19 | most-followed-women-instagram | social-media | Top 10: Most-followed women on Instagram worldwide (crore followers). Flags | tech |
| 20 | best-selling-games | gaming | Top 10: Best-selling video games of all time (crore copies). Glyph initials | tech |
| 21 | india-states-population-2026 | india-states | Most populous Indian states (crore people, latest estimate) | geo |
| 22 | richest-countries-gdp-2026 | world-vs-india | Biggest economies by GDP (where India stands) | world |
| 23 | bollywood-highest-grossing | bollywood-box-office | Highest-grossing Hindi films of all time (titles only) | bollywood |
| 24 | price-2000-vs-2026 | money-then-vs-now | Price of things, 2000 vs 2026 (times costlier) | money |
| 25 | most-subscribed-indian-channels | youtube-internet | Most-subscribed Indian YouTube channels (names only, no logos) | tech |
| 26 | ipl-titles-by-team | cricket | IPL titles by team (team names in text, no logos) | cricket |
| 27 | tallest-statues-world | world-records | Tallest statues in the world (metres) | space |
| 28 | salary-by-profession-india | money-india | Average salary by profession in India (₹ per month) | money |
| 29 | india-longest-rivers | india-geo | Longest rivers flowing through India (km) | geo |
| 30 | t20i-most-sixes | cricket | Most sixes in T20 internationals | cricket |
| 31 | smartphone-users-by-year | youtube-internet | Indian smartphone users, 2010 to 2026 (crore) | tech |
| 32 | fastest-animals | science-fun | Fastest animals on earth (km/h) | geo |
| 33 | petrol-price-by-country | money-world | Petrol price per litre in rupees: India vs other countries | money |
| 34 | india-tallest-buildings | india-cities | Tallest buildings in India (metres) | city |
| 35 | test-most-wickets | cricket | Most Test wickets of all time | cricket |
| 36 | olympic-medals-india | sports | India's Olympic medal count by Games | sports |
| 37 | isro-vs-hollywood-budget | science-fun | ISRO mission budgets vs Hollywood film budgets (₹ crore) | space |
| 38 | india-states-literacy | india-states | Indian states by literacy rate (%) | geo |
| 39 | world-cup-wins-by-country | cricket | Cricket World Cup titles by country (ODI + T20) | cricket |
| 40 | most-populous-countries | world-vs-india | Most populous countries (crore people) | world |
| 41 | internet-speed-by-country | youtube-internet | Mobile internet speed: India vs the world (Mbps) | tech |
| 42 | longest-bridges-india | india-geo | Longest bridges in India (km) | geo |
| 43 | odi-most-runs-india | cricket | Most ODI runs by Indian batters | cricket |
| 44 | biggest-cities-india | india-cities | Biggest Indian cities by population (lakh) | city |
| 45 | cinema-ticket-then-now | money-then-vs-now | Average cinema ticket price by decade (₹) | money |
| 46 | highest-mountains-world | science-fun | Highest mountains in the world (metres) | geo |
| 47 | fastest-trains-world | world-vs-india | Fastest trains in the world vs Vande Bharat (km/h) | world |
| 48 | t20-world-cup-most-runs | cricket | Most runs in T20 World Cups | cricket |
| 49 | upi-transactions-by-year | money-india | UPI transactions per year, 2017 to 2026 (crore) | money |
| 50 | india-states-area | india-states | Largest Indian states by area (sq km) | geo |
| 51 | bollywood-most-expensive-films | bollywood-box-office | Most expensive Hindi films ever made (budget ₹ crore) | bollywood |
| 52 | ipl-most-runs | cricket | Most runs in IPL history | cricket |
| 53 | air-passengers-airports-india | india-cities | Busiest airports in India (passengers per year) | city |
| 54 | t20i-most-wickets | cricket | Top 10: Most wickets in T20 internationals | cricket |
| 55 | india-national-parks-area | india-geo | Top 10: Largest national parks in India (sq km) | geo |
| 56 | largest-countries-area | world-vs-india | Top 10: Largest countries by area (lakh sq km, where India stands) | world |
| 57 | ipl-most-wickets | cricket | Top 10: Most wickets in IPL history | cricket |
| 58 | tallest-buildings-world | world-records | Top 10: Tallest buildings in the world (metres) | city |
| 59 | gold-reserves-by-country | money-world | Top 10: Countries with the biggest gold reserves (tonnes, where India stands) | money |
| 60 | moons-by-planet | science-fun | Planets by number of confirmed moons | space |
| 61 | test-most-runs | cricket | Top 10: Most Test runs of all time | cricket |
| 62 | india-metro-network-length | india-cities | Top 10: Longest metro networks in Indian cities (km) | city |
| 63 | unesco-sites-by-country | world-vs-india | Top 10: Countries with the most UNESCO World Heritage Sites | world |
| 64 | sensex-by-year | money-then-vs-now | Sensex level, 1980 to 2026 (one pillar per milestone year) | money |
| 65 | odi-most-wickets | cricket | Top 10: Most ODI wickets of all time | cricket |
| 66 | longest-rivers-world | science-fun | Top 10: Longest rivers in the world (km) | geo |
| 67 | india-states-gdp | india-states | Top 10: Richest Indian states by GSDP (₹ lakh crore) | geo |
| 68 | fifa-world-cup-titles | sports | FIFA World Cup titles by country | sports |
| 69 | internet-users-by-country | youtube-internet | Internet users by country (crore, where India stands) | tech |
| 70 | odi-highest-team-totals | cricket | Top 10: Highest team totals in ODIs | cricket |
| 71 | heaviest-animals | science-fun | Top 10: Heaviest animals on earth (tonnes) | geo |
| 72 | milk-production-states | india-states | Top 10: Milk-producing Indian states (million tonnes) | geo |
| 73 | remittances-by-country | money-world | Top 10: Countries receiving the most money from abroad ($ billion) | money |
| 74 | international-centuries | cricket | Top 10: Most international centuries, all formats | cricket |
| 75 | planets-by-size | science-fun | Planets by diameter (thousand km, 8 planets) | space |
| 76 | india-highest-peaks | india-geo | Top 10: Highest mountain peaks in India (metres) | geo |
| 77 | asian-games-medals-india | sports | India's Asian Games medal count by Games | sports |
| 78 | highest-dams-india | india-geo | Top 10: Tallest dams in India (metres) | geo |
| 79 | test-highest-scores | cricket | Top 10: Highest individual scores in Test cricket | cricket |
| 80 | tea-producing-countries | world-vs-india | Top 10: Tea-producing countries (lakh tonnes) | food |
| 81 | india-states-coastline | india-states | Indian states by coastline length (km) | geo |
| 82 | gst-collection-by-year | money-india | GST collection per year, FY18 to latest (₹ lakh crore) | money |
| 83 | most-spoken-languages | world-records | Top 10: Most spoken languages in the world (crore speakers) | world |
