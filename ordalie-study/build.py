"""Ordalie Study 0.018 · optical review of 0.017."""

from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables._g_l_y_f import GlyphCoordinates

from fontTools.otlLib.builder import buildLookup, buildPairPosGlyphsSubtable, buildValue

root = Path(__file__).parent


def italic(f):
    # Widen the two rising arms, easing out at the crossing and the terminals.
    g = f["glyf"]["x"]
    for first, last, sign in ((13, 18, 1), (38, 45, -1), (87, 94, -1), (112, 119, 1)):
        for i in range(first, last + 1):
            edge = i in (first, last)
            x, y = g.coordinates[i]
            g.coordinates[i] = x + sign * (1 if edge else 2), y - (0 if edge else sign)
    # Keep the transition into both terminals tangent.
    for i in (40, 114):
        g.flags[i] &= ~1

    # Round the t exit along the original pen angle, like the i and l.
    g = f["glyf"]["t"]
    assert len(g.coordinates) == 28 and not g.program.getBytecode()
    tip = [(277, 105), (292, 120), (302, 121), (317, 113), (317, 103), (312, 95), (296, 79)]
    g.coordinates = GlyphCoordinates(list(g.coordinates[:21]) + tip + list(g.coordinates[23:]))
    g.flags[21:23] = bytes([1, 0, 0, 0, 0, 0, 1])
    g.endPtsOfContours[0] += len(tip) - 2

    # Italic z. Retain the curling tail with a smaller, less abrupt terminal.
    g = f["glyf"]["z"]
    for start, points in [
        (
            50,
            [
                (144, 439),
                (124, 411),
                (111, 370),
                (106, 354),
                (102, 341),
                (95, 329),
                (85, 329),
                (78, 329),
                (68, 336),
                (68, 344),
                (68, 353),
                (71, 368),
                (73, 379),
                (76, 397),
                (79, 424),
                (81, 439),
                (84, 457),
                (88, 468),
                (96, 478),
                (103, 486),
                (111, 493),
                (119, 499),
                (130, 508),
                (143, 516),
                (156, 516),
                (169, 516),
                (199, 509),
            ],
        ),
        (
            85,
            [
                (424, 441),
                (428, 442),
                (435, 458),
                (445, 477),
                (448, 481),
                (455, 495),
                (466, 502),
                (480, 505),
                (485, 506),
                (492, 507),
                (496, 507),
                (502, 507),
                (510, 500),
                (510, 494),
                (509, 484),
                (487, 452),
                (460, 419),
            ],
        ),
        (
            117,
            [
                (198, 70),
                (274, 45),
                (316, 45),
                (338, 45),
                (374, 52),
                (394, 62),
                (402, 66),
                (414, 74),
                (414, 80),
                (414, 85),
                (404, 99),
                (401, 104),
                (396, 112),
                (390, 124),
                (390, 135),
                (390, 151),
                (408, 171),
                (423, 171),
                (445, 171),
                (459, 144),
                (459, 123),
                (459, 88),
                (426, 37),
                (371, 3),
                (311, -14),
            ],
        ),
        (0, [(281, -14), (240, -14), (172, 9)]),
    ]:
        for i, point in enumerate(points, start):
            g.coordinates[i] = point


def roman(f):
    # Correct only the 500 master. The book masters keep their outlines.
    shoulder = [(173, 486), (174, 463), (175, 451), (175, 447), (176, 441), (178, 440)]
    arch = [
        (182, 485),
        (183, 464),
        (183, 446),
        (183, 442),
        (185, 440),
        (188, 441),
        (197, 450),
        (200, 454),
        (207, 462),
        (217, 471),
    ]
    for name, i, points in [
        (
            "Y",
            59,
            [
                (294, 390),
                (302, 373),
                (307, 362),
                (309, 358),
                (312, 351),
                (315, 350),
                (317, 352),
                (320, 360),
                (322, 365),
                (327, 377),
                (334, 393),
            ],
        ),
        (
            "K",
            39,
            [
                (229, 376),
                (229, 334),
                (229, 329),
                (231, 326),
                (234, 328),
                (242, 338),
                (248, 343),
                (253, 349),
                (263, 361),
            ],
        ),
        (
            "K",
            145,
            [
                (341, 344),
                (336, 353),
                (334, 356),
                (331, 360),
                (329, 360),
                (327, 359),
                (322, 353),
                (316, 346),
                (310, 339),
                (292, 318),
                (250, 267),
            ],
        ),
        ("n", 39, shoulder + [(181, 440), (189, 449), (198, 459), (206, 467), (212, 473)]),
        ("eng", 39, shoulder + [(181, 440), (189, 449), (198, 459), (206, 467), (212, 473)]),
        ("m", 39, shoulder + [(181, 440), (190, 450), (203, 464), (211, 471)]),
        (
            "m",
            54,
            [
                (492, 478),
                (500, 465),
                (503, 455),
                (504, 451),
                (507, 442),
                (510, 441),
                (513, 442),
                (520, 449),
                (524, 453),
                (529, 459),
                (539, 469),
                (547, 476),
            ],
        ),
        ("h", 37, arch),
        ("hcircumflex", 83, arch),
        ("hbar", 71, [(x - 29, y - 19) for x, y in arch]),
    ]:
        d = next(v for v in f["gvar"].variations[name] if v.axes["wght"][1] == 1).coordinates
        for j, (x, y) in enumerate(points, i):
            a, b = f["glyf"][name].coordinates[j]
            d[j] = x - a, y - b


def apostrophes(f):
    # Offset only the closest overhangs around high accents and the I serif.
    extras = (
        {"’": {"Î": 17, "Ï": 10, "I": 10}}
        if "fvar" not in f
        else {
            "’": {"î": 16, "ï": 16, "Î": 16, "Ï": 13, "I": 15},
            "'": {"î": 7, "ï": 16, "Î": 14, "Ï": 19},
        }
    )
    cmap = f.getBestCmap()
    pairs = {
        (cmap[ord(left)], cmap[ord(right)]): (buildValue({"XAdvance": delta}), None)
        for left, row in extras.items()
        for right, delta in row.items()
    }
    table = f["GPOS"].table
    lookups = table.LookupList
    sub = buildPairPosGlyphsSubtable(pairs, f.getReverseGlyphMap())
    index = len(lookups.Lookup)
    lookups.Lookup.append(buildLookup([sub]))
    lookups.LookupCount = index + 1
    for rec in table.FeatureList.FeatureRecord:
        if rec.FeatureTag == "kern":
            rec.Feature.LookupListIndex.append(index)
            rec.Feature.LookupCount = len(rec.Feature.LookupListIndex)


for style in ("Variable", "Italic"):
    f = TTFont(root / "source" / f"OrdalieStudy017-{style}.woff2", recalcTimestamp=False)
    # Preserve the approved release timestamps for byte-for-byte rebuilds.
    f["head"].modified = 3880188788 if style == "Variable" else 3880188789
    if style == "Variable":
        roman(f)
    else:
        italic(f)
    apostrophes(f)
    for record in f["name"].names:
        if record.nameID in (1, 3, 4, 5, 6, 16, 25):
            record.string = record.toUnicode().replace("017", "018").encode(record.getEncoding())
    f["head"].fontRevision = 0.018
    for ext in ("ttf", "woff2"):
        f.flavor = None if ext == "ttf" else ext
        folder = root / "fonts" / ("ttf" if ext == "ttf" else "webfonts")
        folder.mkdir(parents=True, exist_ok=True)
        f.save(folder / f"OrdalieStudy018-{style}.{ext}")
