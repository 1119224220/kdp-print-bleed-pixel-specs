# Amazon KDP Paperback & Coloring Book Print Specs (300 DPI Bleed & Margins)

Machine-readable CSV/JSON lookup tables and a zero-dependency validator for **16 Amazon KDP paperback trim sizes**, exact **bleed dimensions** (`+0.125"` outer edge, `+0.125"` top, `+0.125"` bottom), **300 DPI pixel targets**, and **inside gutter margins by page count**.

- **Free watermark-free KDP coloring book interior generator**: [Huepad KDP Interior Tool](https://huepad.cc/kdp-coloring-book-interior)
- **Full bleed, safe-zone & DPI reference guide**: [KDP Coloring Book Bleed, Margins & 300 DPI Pixel Sizes](https://huepad.cc/guides/kdp-coloring-book-bleed-margins-and-dpi-specs)
- **Line-art contrast & threshold guide**: [Photo to Line Art: Threshold, Contrast & Stroke Guide](https://huepad.cc/guides/photo-to-line-art-contrast-and-threshold-guide)

## Most Used Trim & Bleed Sizes at 300 DPI

| Trim Size (in) | With Bleed (in) | No-Bleed (300 DPI px) | With-Bleed (300 DPI px) |
|---|---|---|---|
| 6.0 × 9.0 | 6.125 × 9.25 | 1800 × 2700 | **1838 × 2775** |
| 7.0 × 10.0 | 7.125 × 10.25 | 2100 × 3000 | **2138 × 3075** |
| 8.0 × 10.0 | 8.125 × 10.25 | 2400 × 3000 | **2438 × 3075** |
| 8.5 × 8.5 | 8.625 × 8.75 | 2550 × 2550 | **2588 × 2625** |
| 8.5 × 11.0 | 8.625 × 11.25 | 2550 × 3300 | **2588 × 3375** |
| 8.27 × 11.69 | 8.395 × 11.94 | 2481 × 3507 | **2518 × 3582** |

## Inside Gutter Margin Minimums

| Page Count | Min Inside Gutter | Min Outside (No Bleed) | Min Outside (With Bleed) |
|---|---:|---:|---:|
| 24–150 | 0.375 in | 0.25 in | 0.375 in |
| 151–300 | 0.500 in | 0.25 in | 0.375 in |
| 301–500 | 0.625 in | 0.25 in | 0.375 in |
| 501–700 | 0.750 in | 0.25 in | 0.375 in |
| 701–828 | 0.875 in | 0.25 in | 0.375 in |

## Quick Pixel Check

```bash
python3 validate_kdp_px.py 2588 3375
# Input 2588x3375 px -> matches: [('8.5x11', 'with_bleed')]
```

## License

MIT / CC-BY-4.0 (attribution: [huepad.cc](https://huepad.cc/)).
