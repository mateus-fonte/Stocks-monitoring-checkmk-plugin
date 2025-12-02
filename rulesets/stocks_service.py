#!/usr/bin/env python3
# Copyright (C) 2024 Checkmk GmbH - License: GNU General Public License v2
# This file is part of Checkmk (https://checkmk.com). It is subject to the terms and
# conditions defined in the file COPYING, which is part of this source code package.

from cmk.rulesets.v1 import Label, Title
from cmk.rulesets.v1.form_specs import (
    BooleanChoice,
    DefaultValue,
    DictElement,
    Dictionary,
    Float,
    LevelDirection,
    SimpleLevels,
)
from cmk.rulesets.v1.rule_specs import CheckParameters, HostAndItemCondition, Topic

def _parameter_form() -> Dictionary:
    return Dictionary(
        elements={
            "enabled": DictElement(
                parameter_form=BooleanChoice(
                    title=Title("Expected monitoring state"),
                    label=Label("Monitoring expected to be enabled"),
                ),
                required=True,
            ),
            "price_threshold": DictElement(
                parameter_form=SimpleLevels(
                    level_direction=LevelDirection.LOWER,
                    form_spec_template=Float(),
                    prefill_fixed_levels=DefaultValue(value=(200.0, 150.0)),
                    title=Title("Price monitoring threshold"),
                ),
                required=True,
            ),
            "volume_threshold": DictElement(
                parameter_form=SimpleLevels(
                    level_direction=LevelDirection.LOWER,
                    form_spec_template=Float(),
                    prefill_fixed_levels=DefaultValue(value=(1000000.0, 500000.0)),
                    title=Title("Volume monitoring threshold"),
                ),
                required=True,
            ),
        }
    )

rule_spec_stocks_service = CheckParameters(
    name="stocks",
    topic=Topic.APPLICATIONS,
    parameter_form=_parameter_form,
    title=Title("Stock Monitoring Service"),
    condition=HostAndItemCondition(item_title=Title("Stock Symbol")),
)
