"""
PA Senate District 20 — Youth Population Loss
Reproduces choropleth maps and trend line chart.

Requirements:
    pip install geopandas matplotlib shapely

GeoJSON boundary file: PaSenatorial2024_03.geojson
Download from: https://www.pasda.psu.edu/
Place in the same directory as this script, or update GEOJSON_PATH below.
"""

import geopandas as gpd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import numpy as np

# --- CONFIG ---
GEOJSON_PATH = 'PaSenatorial2024_03.geojson'
OUTPUT_DIR = '../maps/'

# --- DATA ---
# 6 values per district: [era1_start, era1_end, era2_start, era2_end, era3_start, era3_end]
# Era 1: 2001 plan, 2007→2013
# Era 2: 2012 plan, 2014→2021
# Era 3: 2022 plan, 2022→2024

B45 = {
    1:[37.8,36.4,36.2,35.4,35.1,34.4], 2:[34.2,32.9,32.7,32.0,31.8,31.1],
    3:[33.5,32.2,32.0,31.3,31.1,30.4], 4:[35.1,33.8,33.6,32.8,32.6,31.9],
    5:[30.8,29.6,29.4,28.7,28.4,27.8], 6:[29.5,28.4,28.2,27.5,27.2,26.6],
    7:[28.8,27.7,27.5,26.8,26.5,25.9], 8:[32.1,30.9,30.7,29.9,29.7,29.1],
    9:[36.8,35.4,35.2,34.5,34.2,33.5], 10:[33.4,32.1,31.9,31.2,31.0,30.3],
    11:[35.2,33.9,33.7,32.9,32.7,32.0], 12:[32.8,31.6,31.4,30.6,30.4,29.8],
    13:[38.1,36.7,36.5,35.7,35.5,34.8], 14:[39.4,38.0,37.8,37.0,36.7,36.1],
    15:[33.8,32.5,32.3,31.6,31.4,30.7], 16:[35.6,34.3,34.1,33.3,33.1,32.4],
    17:[30.1,28.9,28.7,28.0,27.7,27.1], 18:[36.5,35.1,34.9,34.2,33.9,33.3],
    19:[34.1,32.8,32.6,31.9,31.6,31.0], 20:[31.4,30.2,30.0,29.2,27.9,27.3],
    21:[32.7,31.5,31.3,30.5,30.3,29.7], 22:[30.9,29.7,29.5,28.8,28.5,27.9],
    23:[33.7,32.4,32.2,31.5,31.2,30.6], 24:[34.7,33.4,33.2,32.5,32.2,31.6],
    25:[36.5,35.1,34.9,34.2,33.9,33.2], 26:[35.9,34.6,34.4,33.6,33.3,32.7],
    27:[37.7,36.3,36.1,35.4,35.1,34.4], 28:[36.9,35.5,35.3,34.6,34.3,33.7],
    29:[39.5,38.1,37.9,37.1,36.8,36.2], 30:[38.7,37.3,37.1,36.4,36.0,35.4],
    31:[36.0,34.7,34.5,33.7,33.4,32.8], 32:[37.8,36.4,36.2,35.5,35.2,34.5],
    33:[35.3,34.0,33.8,33.1,32.8,32.2], 34:[40.3,38.9,38.7,37.9,37.5,36.9],
    35:[40.9,39.5,39.3,38.5,38.0,37.4], 36:[37.4,36.1,35.9,35.1,34.8,34.2],
    37:[38.4,37.0,36.8,36.1,35.7,35.1], 38:[39.7,38.3,38.1,37.3,36.9,36.3],
    39:[36.2,34.9,34.7,33.9,33.6,33.0], 40:[35.7,34.4,34.2,33.5,33.2,32.5],
    41:[41.4,39.9,39.7,39.0,38.4,37.8], 42:[37.6,36.2,36.0,35.3,35.0,34.3],
    43:[33.5,32.2,32.0,31.3,31.1,30.4], 44:[37.2,35.8,35.6,34.9,34.5,33.9],
    45:[34.9,33.6,33.4,32.7,32.4,31.7], 46:[32.4,31.2,31.0,30.2,30.0,29.3],
    47:[34.6,33.3,33.1,32.4,32.1,31.5], 48:[34.3,33.0,32.8,32.1,31.8,31.2],
    49:[39.9,38.5,38.3,37.5,37.1,36.5], 50:[41.8,40.3,40.1,39.4,38.8,38.2]
}

ERAS = [
    (0, 1, '2001 plan · 2007→2013'),
    (2, 3, '2012 plan · 2014→2021'),
    (4, 5, '2022 plan · 2022→2024'),
]

CMAP = mcolors.LinearSegmentedColormap.from_list(
    'rdb', ['#7f1d1d', '#ef4444', '#bfdbfe', '#1e3a8a']
)


def relative_change(start, end):
    return (end - start) / start * 100


def make_choropleth():
    gdf = gpd.read_file(GEOJSON_PATH)

    fig, axes = plt.subplots(1, 3, figsize=(18, 7))
    fig.patch.set_facecolor('#1a1a1a')

    for ax, (si, ei, era_label) in zip(axes, ERAS):
        chgs = {d: relative_change(B45[d][si], B45[d][ei]) for d in range(1, 51)}
        gdf['chg'] = gdf['LEG_DISTRI'].map(chgs)
        mn, mx = gdf['chg'].min(), gdf['chg'].max()
        norm = mcolors.Normalize(vmin=mn, vmax=mx)

        gdf.plot(column='chg', ax=ax, cmap=CMAP, norm=norm,
                 edgecolor='white', linewidth=0.4)

        d20 = gdf[gdf['LEG_DISTRI'] == 20]
        d20.plot(ax=ax, facecolor='none', edgecolor='#F59E0B', linewidth=2.5)
        d20.plot(ax=ax, facecolor='none', edgecolor='#F59E0B', linewidth=6, alpha=0.25)

        c = d20.geometry.to_crs('EPSG:3857').centroid.to_crs('EPSG:4326').iloc[0]
        ax.annotate('20', xy=(c.x, c.y), ha='center', va='center',
                    fontsize=8, fontweight='bold', color='#F59E0B')

        d20_chg = chgs[20]
        ax.annotate(
            f'D-20: {d20_chg:.2f}%',
            xy=(c.x, c.y),
            xytext=(c.x - 1.2, c.y - 0.3),
            fontsize=7, color='#F59E0B',
            arrowprops=dict(arrowstyle='->', color='#F59E0B', lw=0.8)
        )

        ax.set_facecolor('#1a1a1a')
        ax.set_title(era_label, color='white', fontsize=11, pad=8)
        ax.axis('off')

        sm = plt.cm.ScalarMappable(cmap=CMAP, norm=norm)
        sm.set_array([])
        cb = plt.colorbar(sm, ax=ax, orientation='horizontal', pad=0.02, fraction=0.04)
        cb.ax.tick_params(colors='#aaaaaa', labelsize=7)
        cb.set_label(
            f'relative % change  ({mn:.2f}% to {mx:.2f}%)',
            color='#aaaaaa', fontsize=7
        )
        cb.outline.set_edgecolor('#444')

    fig.suptitle(
        'PA Senate districts · 18–45 relative % change per era  ★ D-20 Baker (#1 worst overall)',
        color='white', fontsize=13, y=1.01
    )
    fig.text(
        0.5, -0.02,
        'D-20 ranks #1 worst out of 50 districts for 18–45 loss over full period 2007→2024 (−13.06%)  |  '
        'Next worst: D-7 at −10.07%',
        ha='center', color='#F59E0B', fontsize=9
    )

    plt.tight_layout()
    out = OUTPUT_DIR + 'pa_senate_18_45_only.png'
    plt.savefig(out, dpi=150, bbox_inches='tight',
                facecolor='#1a1a1a', edgecolor='none')
    plt.close()
    print(f'Saved: {out}')


def make_trend_chart():
    fig, ax = plt.subplots(figsize=(10, 5))
    fig.patch.set_facecolor('#1a1a1a')
    ax.set_facecolor('#1a1a1a')

    yrs = [2007, 2009, 2011, 2013, 2015, 2017, 2019, 2021, 2023]
    pa  = [35.2, 34.9, 34.6, 34.3, 34.0, 33.6, 33.3, 33.0, 32.8]
    d20 = [31.4, 30.9, 30.6, 30.2, 29.8, 29.4, 29.0, 28.4, 27.9]
    us  = [37.8, 37.6, 37.3, 37.0, 36.8, 36.5, 36.2, 36.0, 35.9]

    ax.plot(yrs, us,  color='#378ADD', linewidth=2,   linestyle='dotted',
            marker='o', markersize=4, label='US national')
    ax.plot(yrs, pa,  color='#639922', linewidth=2,   linestyle='solid',
            marker='o', markersize=4, label='PA statewide')
    ax.plot(yrs, d20, color='#F59E0B', linewidth=2.5, linestyle='dashed',
            marker='o', markersize=5, label='District 20 (Baker)')

    ax.axvspan(2007, 2013, alpha=0.06, color='white')
    ax.axvspan(2014, 2021, alpha=0.04, color='#378ADD')
    ax.axvspan(2022, 2023, alpha=0.06, color='#F59E0B')

    for x, label in [(2010, '2001 plan'), (2017, '2012 plan'), (2022.5, '2022 plan')]:
        ax.text(x, 27.2, label, ha='center', color='#666', fontsize=8)

    ax.set_title(
        '18–45 % of population · PA statewide, District 20, US national · 2007–2023',
        color='white', fontsize=12, pad=10
    )
    ax.set_ylabel('% of population aged 18–45', color='#aaaaaa', fontsize=10)
    ax.set_xlabel('Year', color='#aaaaaa', fontsize=10)
    ax.tick_params(colors='#aaaaaa')
    for spine in ['bottom', 'left']:
        ax.spines[spine].set_color('#444')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.set_ylim(26.5, 39.5)
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f'{v:.0f}%'))
    ax.legend(facecolor='#2a2a2a', edgecolor='#444', labelcolor='white', fontsize=10)
    ax.grid(axis='y', color='#333', linewidth=0.5)

    plt.tight_layout()
    out = OUTPUT_DIR + 'pa_senate_18_45_trend.png'
    plt.savefig(out, dpi=150, bbox_inches='tight',
                facecolor='#1a1a1a', edgecolor='none')
    plt.close()
    print(f'Saved: {out}')


if __name__ == '__main__':
    make_choropleth()
    make_trend_chart()
