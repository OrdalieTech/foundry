# Ordalie Study

A serif for Ordalie’s titles and editorial pages, designed to sit next to Ordalie Sans. The roman has a variable weight axis from 360 to 500, with 400 as the default. The italic is a separate drawing at 400.

## Use

Install both [desktop files](fonts/ttf) and select **Ordalie Study 020**. For the web, serve the two [WOFF2 files](fonts/webfonts) and keep the license with them.

```css
@font-face {
  font-family: 'Ordalie Study';
  src: url('fonts/webfonts/OrdalieStudy020-Variable.woff2') format('woff2');
  font-weight: 360 500;
  font-display: swap;
}
@font-face {
  font-family: 'Ordalie Study';
  src: url('fonts/webfonts/OrdalieStudy020-Italic.woff2') format('woff2');
  font-style: italic;
  font-weight: 400;
  font-display: swap;
}
```

Start at 400 with normal kerning. Try −0.02em for titles and normal spacing for continuous reading. The upright also includes small caps and an optional Ordalie wordmark in `ss01`. Set the complete word in one text run to use it.

## What changed in 0.020

- In the roman, straight stems, bowls and `a` leave more room before v, w and y, so `dy` and `ly` match the rest of the word.
- Both styles are slightly tighter before x, and the italic before s.
- Roman capitals with facing stems, as in MINISTÈRE, have a little more room.
- The word space before j and J no longer looks closed in the roman.

These are kerning changes only. Outlines, glyph widths and vertical metrics are the same as in 0.019, and a paragraph changes length by about 0.2% at most. The TTF files are the sources. Earlier files are in the [Git history](https://github.com/OrdalieTech/foundry/tree/754076e/ordalie-study).

## Credits

Ordalie Study is derived from [Source Serif 4](https://github.com/adobe-fonts/source-serif). It is distributed under the [SIL Open Font License 1.1](OFL.txt).
