# Ordalie Study

A serif for Ordalie’s titles and editorial pages, designed to sit next to Ordalie Sans. The roman has a variable weight axis from 360 to 500, with 400 as the default. The italic is a separate drawing at 400.

## Use

Install both [desktop files](fonts/ttf) and select **Ordalie Study 018**. For the web, serve the two [WOFF2 files](fonts/webfonts) and keep the license with them.

```css
@font-face {
  font-family: 'Ordalie Study';
  src: url('fonts/webfonts/OrdalieStudy018-Variable.woff2') format('woff2');
  font-weight: 360 500;
  font-display: swap;
}
@font-face {
  font-family: 'Ordalie Study';
  src: url('fonts/webfonts/OrdalieStudy018-Italic.woff2') format('woff2');
  font-style: italic;
  font-weight: 400;
  font-display: swap;
}
```

Start at 400 with normal kerning. Try −0.02em for titles and normal spacing for continuous reading. The upright also includes small caps and an optional Ordalie wordmark in `ss01`. Set the complete word in one text run to use it.

## Rebuild 0.018

Use Python 3.13 in a virtual environment.

```sh
python -m pip install -r requirements.txt
python build.py
```

The build starts with the two 0.017 masters in [source](source). It adjusts the heavier roman joins, refines italic t, x and z, and adds kerning for apostrophes next to I and accented forms. The inputs carry the earlier design work. The script reproduces the final revision from those inputs.

## Credits

Ordalie Study is derived from [Source Serif 4](https://github.com/adobe-fonts/source-serif). It is distributed under the [SIL Open Font License 1.1](OFL.txt).
