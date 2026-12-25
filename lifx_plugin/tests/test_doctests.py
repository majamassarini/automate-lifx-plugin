# SPDX-FileCopyrightText: 2021 Maja Massarini
# SPDX-License-Identifier: AGPL-3.0-only

import doctest
import lifx_plugin


def load_tests(loader, tests, ignore):
    tests.addTests(doctest.DocTestSuite(lifx_plugin.gateway))
    tests.addTests(doctest.DocTestSuite(lifx_plugin.message))
    tests.addTests(doctest.DocTestSuite(lifx_plugin.trigger))
    tests.addTests(doctest.DocTestSuite(lifx_plugin.command))

    return tests
