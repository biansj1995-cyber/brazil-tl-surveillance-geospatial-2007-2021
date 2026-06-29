# Brazil LTAN Population/Skeleton Repair

## Scope

This repair removes municipality code 510183 from 2007-2021 derived analysis files.
The code had zero LTAN cases in the event-count table and a constant imputed population in 2007-2021.

## Files Written

- `analysis_outputs\cl_ntd\brazil_sinan\integrated_quality_model\ijid_population_skeleton_repair\ibge_municipality_population_denominators_2007_2021_repaired5570.csv`
- `analysis_outputs\cl_ntd\brazil_sinan\integrated_quality_model\ijid_population_skeleton_repair\brazil_municipality_coordinates_preliminary_repaired5570.csv`
- `analysis_outputs\cl_ntd\brazil_sinan\integrated_quality_model\ijid_population_skeleton_repair\modis_municipality_month_2007_2021_repaired5570.csv`
- `analysis_outputs\cl_ntd\brazil_sinan\integrated_quality_model\ijid_population_skeleton_repair\brazil_ltan_integrated_municipality_month_panel_2007_2021_repaired5570.csv.gz`

## Main Impact

- Integrated panel rows after repair: 1,002,600.
- Notified case total is unchanged because 510183 had zero cases.
- The repaired skeleton has 5,570 municipality codes.

## Population Denominator Status

After removing 510183, the population file still has fully imputed 2007 and 2010 denominators because the available SIDRA 6579 raw files do not return those years.
These years should be described as linearly interpolated from adjacent observed estimates unless official 2007 and 2010 municipal denominators are added.

event_year,municipalities,observed_denominators,imputed_denominators,population_total,observed_pct,note
2007,5570,0,5570,188238492,0.0,SIDRA 6579 raw files did not return this year; values are linearly interpolated from adjacent observed years.
2008,5570,5565,5,189655694,99.91023339317773,
2009,5570,5565,5,191523501,99.91023339317773,
2010,5570,0,5570,191972822,0.0,SIDRA 6579 raw files did not return this year; values are linearly interpolated from adjacent observed years.
2011,5570,5565,5,192422158,99.91023339317773,
2012,5570,5570,0,193946886,100.0,
2013,5570,5570,0,201032714,100.0,
2014,5570,5570,0,202768562,100.0,
2015,5570,5570,0,204450049,100.0,
2016,5570,5570,0,206081432,100.0,
2017,5570,5570,0,207660929,100.0,
2018,5570,5570,0,208494900,100.0,
2019,5570,5570,0,210147125,100.0,
2020,5570,5570,0,211755692,100.0,
2021,5570,5570,0,213317639,100.0,
