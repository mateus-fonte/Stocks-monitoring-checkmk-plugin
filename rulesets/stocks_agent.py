#!/usr/bin/env python3
# Copyright (C) 2024 Checkmk GmbH - License: GNU General Public License v2
# This file is part of Checkmk (https://checkmk.com). It is subject to the terms and
# conditions defined in the file COPYING, which is part of this source code package.

from cmk.rulesets.v1 import Label, Title
from cmk.rulesets.v1.form_specs import DefaultValue, DictElement, Dictionary, Integer, String, List
from cmk.rulesets.v1.rule_specs import SpecialAgent, Topic

def _parameter_form() -> Dictionary:
    return Dictionary(
        elements={
            "company_count": DictElement(
                parameter_form=Integer(
                    prefill=DefaultValue(5), label=Label("Number of companies to monitor")
                ),
                required=True,
            ),
        }
    )

rule_spec_stocks_agent = SpecialAgent(
    name="stocks",
    title=Title("Stock Monitoring Agent"),
    parameter_form=_parameter_form,
    topic=Topic.GENERAL,
)
