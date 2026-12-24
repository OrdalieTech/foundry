# Ordalie Study

A serif for Ordalie’s titles and editorial pages, designed to sit next to Ordalie Sans. The roman has a variable weight axis from 360 to 500, with 400 as the default. The italic is a separate drawing at 400.

## Use

Install both [desktop files](fonts/ttf) and select **Ordalie Study 019**. For the web, serve the two [WOFF2 files](fonts/webfonts) and keep the license with them.

```css
@font-face {
  font-family: 'Ordalie Study';
  src: url('fonts/webfonts/OrdalieStudy019-Variable.woff2') format('woff2');
  font-weight: 360 500;
  font-display: swap;
}
@font-face {
  font-family: 'Ordalie Study';
  src: url('fonts/webfonts/OrdalieStudy019-Italic.woff2') format('woff2');
  font-style: italic;
  font-weight: 400;
  font-display: swap;
}
```

Start at 400 with normal kerning. Try −0.02em for titles and normal spacing for continuous reading. The upright also includes small caps and an optional Ordalie wordmark in `ss01`. Set the complete word in one text run to use it.

## What changed in 0.019

- The tail of y, j and J is one continuous stroke into its ball.
- Diagonals are straight, arches join their stems cleanly, and round letters and figures have even curves.
- Glyph widths, kerning, vertical metrics and OpenType features are the same as in 0.018, so existing text does not reflow.

Version 0.019 was redrawn directly from the 0.018 outlines. The TTF files are its sources. The earlier files and their build script are in the [Git history](https://github.com/OrdalieTech/foundry/tree/515832487e94d85bcaae55077dfef5e22f1bf53a/ordalie-study).

## Credits

Ordalie Study is derived from [Source Serif 4](https://github.com/adobe-fonts/source-serif). It is distributed under the [SIL Open Font License 1.1](OFL.txt).
