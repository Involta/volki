[![Download Involta Volki for free (ZIP)](specimen/cover.png)](https://github.com/Involta/volki/raw/refs/heads/main/download/Involta-Volki.zip)

**[Download the family](https://github.com/Involta/volki/raw/refs/heads/main/download/Involta-Volki.zip)** &nbsp; · &nbsp; [Try offline (ZIP)](https://github.com/Involta/volki/raw/refs/heads/main/download/Involta-Volki-Demo.zip) &nbsp; · &nbsp; [Use on the web](#use-on-the-web) &nbsp; · &nbsp; [Source files](sources) &nbsp; · &nbsp; [По-русски](README.ru.md)

**Involta Volki** is a typeface for interfaces. Every word and number on the cover is set in Volki.

Every letter we write was passed down to us. This is our gift to everyone who writes next. **Free forever.**

## The family

![Involta Volki in English and Russian](specimen/weights.png)

Basic Latin and Russian Cyrillic, including Ёё. Version 1.000 comes in six upright weights with 199 encoded characters each. Available as [TTF](fonts/ttf) and [WOFF2](fonts/woff2).

## Try the font

Unzip the [offline demo](https://github.com/Involta/volki/raw/refs/heads/main/download/Involta-Volki-Demo.zip) and open `Involta-Volki.html` in your browser. Type your own text and compare all six weights.

## Install

Unzip the [download](https://github.com/Involta/volki/raw/refs/heads/main/download/Involta-Volki.zip), open the files in `fonts/ttf` and select **Install**. Look for **Involta Volki** in your font menu.

## Use on the web

Copy [fonts](fonts) beside your HTML file. Keep the stylesheet and `woff2` folder together.

```html
<link rel="stylesheet" href="./fonts/volki.css">
<style>
  body { font-family: "Involta Volki", sans-serif; }
  h1 { font-weight: 700; }
</style>
```

## Build from source

We reconstructed the [editable sources](sources) from the published 1.000 release. Each weight has a UFO project for outlines and spacing, plus a TTX file for kerning and other OpenType tables.

[Download the project](https://github.com/Involta/volki/archive/refs/heads/main.zip) and follow the [build guide](docs/BUILD.md) to reproduce all six TTFs and six WOFF2s byte for byte.

## Make it yours

Use Volki in personal and commercial work. You can also modify and redistribute the fonts under the [SIL Open Font License 1.1](OFL.txt). Include the copyright notice and license when sharing the fonts. The font files may not be sold on their own.

If a letter looks wrong, [show us](https://github.com/Involta/volki/issues/new). A screenshot, the text, weight, size and app help us reproduce it.

Want to draw an italic or add support for your language? [Tell us what you have in mind](https://github.com/Involta/volki/issues/new).

[Release notes](FONTLOG.txt) &nbsp; · &nbsp; [Font checks](tools/check.py) &nbsp; · &nbsp; [Involta](https://involta.ru/)
