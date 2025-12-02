#!/usr/bin/env python3
# Copyright (C) 2019 Checkmk GmbH - License: GNU General Public License v2
# This file is part of Checkmk (https://checkmk.com). It is subject to the terms and
# conditions defined in the file COPYING, which is part of this source code package.

from cmk.graphing.v1 import Title
from cmk.graphing.v1.graphs import Graph, MinimalRange
from cmk.graphing.v1.metrics import Color, DecimalNotation, Metric, Unit, StrictPrecision
from cmk.graphing.v1.perfometers import Closed, FocusRange, Open, Perfometer

metric_price = Metric(
    name="price",
    title=Title("Price"),
    unit=Unit(DecimalNotation(""),StrictPrecision(2)),
    color=Color.RED,
)
metric_volume = Metric(
    name="volume",
    title=Title("Volume"),
    unit=Unit(DecimalNotation("")),
    color=Color.ORANGE,
)
graph_price = Graph(
    name="price",
    title=Title("Price"),
    simple_lines=["price"],
    minimal_range=MinimalRange(0, 1000),
)
graph_volume = Graph(
    name="volume",
    title=Title("Volume"),
    simple_lines=["volume"],
    minimal_range=MinimalRange(0,5000000),
)
