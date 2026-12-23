Rail travel in Spain is up by a third since 2019, before the pandemic. In Greece it is down by more than 40%. This dataset gives how far people travel by train in 33 European countries and the EU since 2004, by year, in total and for each resident.

Updated annually, in stages, as countries report to Eurostat. The latest figures are for 2025.

## What stands out

- **Most countries are back above 2019.** That is so in 16 of the 24 countries that can be compared. Croatia, Slovenia, Portugal, Spain and Lithuania are all up by more than 30%. Poland isn't among the 24, because this table has no 2019 figure for it, but [another Eurostat table](https://ec.europa.eu/eurostat/databrowser/view/rail_pa_typepas/default/table?lang=en) shows it up by about 40%.
- **Spain's trains carry people almost twice as far as in 2004.** The total went from 20 billion passenger-kilometres to 38 billion. A passenger-kilometre is one person travelling one kilometre.
- **Greece has lost more than half its rail travel since 2004.** The total was 1.7 billion passenger-kilometres then and 0.7 billion in 2025.
- **Switzerland leads for its size.** Its trains covered 2,600 passenger-kilometres for each resident in 2025. Hungary, Austria and France had 1,600 to 1,700 (Hungary's figure rose when it changed method in 2024), Germany 1,300 and Spain 800. Greece and Türkiye had about 70.
- **Germany and France are at their highest since 2004,** at 112 billion and 111 billion passenger-kilometres. In 2023, the last year with an EU total in this table, the two countries made up almost half of it.

## Data

`data/rail-travel.csv` has one row per country and year: passenger-kilometres, the number of trips, average population and passenger-kilometres for each resident. We worked out the last one. `new_method` is `yes` where Eurostat marks a break in the figures.

## Caveats

- **It counts travel inside each country, whoever is on the train.** Visitors and people passing through are in it, so the figure for each resident isn't how far the average resident goes.
- **Metros, trams and light rail are left out,** where that is all a company runs. Some suburban lines count and others don't.
- **Some years are missing.** Belgium has no figure after 2011, Poland none for 2018 to 2024, Hungary none for 2015 to 2023 and the Netherlands none for 2008 to 2014. Eurostat marks most of these as confidential, and the EU has no total for many years. Poland's figures for those years are in [Eurostat's table of the larger companies](https://ec.europa.eu/eurostat/databrowser/view/rail_pa_typepas/default/table?lang=en). France, Italy, Luxembourg and Montenegro miss a year or two.
- **Some countries start later:** Bulgaria in 2006, Switzerland in 2008, North Macedonia in 2009, Montenegro in 2013, Bosnia and Herzegovina in 2014 and Ukraine in 2020.
- **Hungary and the Netherlands changed method in 2024.** Don't compare them with earlier years. We left them out of the count of countries above 2019.
- **Methods differ.** Countries work from ticket sales or travel surveys. The number of trips is less reliable for comparing countries than the distance, because one journey can be counted more than once.
- **The newest figures can be revised,** and some population figures for 2025 are provisional.
- **The United Kingdom and Kosovo are left out.** Eurostat doesn't allow commercial reuse of its data for countries outside the EU, its candidates and the European Free Trade Association. For Great Britain see [rail passenger journeys](https://datahub.io/core/gb-rail-passenger-journeys).

The data doesn't show why travel rises or falls.

## Source and licence

Source: Eurostat, tables [rail_pa_total](https://ec.europa.eu/eurostat/databrowser/view/rail_pa_total/default/table?lang=en) (rail passengers) and [demo_gind](https://ec.europa.eu/eurostat/databrowser/view/demo_gind/default/table?lang=en) (average population), retrieved 23 December 2026. The definitions are in Eurostat's [reference metadata](https://ec.europa.eu/eurostat/cache/metadata/en/rail_pa_esms.htm).

Licence: free to reuse with credit. [Eurostat's notice](https://ec.europa.eu/eurostat/help/copyright-notice) says: "Reuse of statistical data, metadata, publications, and other dissemination tools published on this website for commercial or non-commercial purposes is authorised provided the source is acknowledged." The totals and trips are as published. The figures for each resident are DataHub's, and Eurostat is not responsible for them or for this version. DataHub's own work is offered under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Upkeep

Living: a [GitHub Actions workflow](https://github.com/datasets/europe-rail-travel/blob/main/.github/workflows/update.yml) downloads both tables on the 19th of January, April, July and October. The build stops if a table's layout changes or countries go missing. To refresh by hand, run `scripts/fetch.py` and then `scripts/build.py` (Python 3, standard library only).
