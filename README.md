# automate-lifx-plugin
[![Build](https://github.com/majamassarini/automate-lifx-plugin/actions/workflows/build.yml/badge.svg?branch=main)](https://github.com/majamassarini/automate-lifx-plugin/actions/workflows/build.yml)
[![codecov](https://codecov.io/gh/majamassarini/automate-lifx-plugin/branch/main/graph/badge.svg)](https://codecov.io/gh/majamassarini/automate-lifx-plugin)
[![Documentation Status](https://readthedocs.org/projects/automate-lifx-plugin/badge/?version=latest)](https://automate-lifx-plugin.readthedocs.io/en/latest/?badge=latest)

The **LIFX** plugin for [automate-home](https://github.com/majamassarini/automate-home):
it drives LIFX bulbs over the local network, with
[lifx-lib](https://github.com/majamassarini/lifx-lib).

## Installation

```shell
pip install automate-lifx-plugin
```

automate-home's brain loads it when its `configuration.ini` has a
`[lifx]` section.

## Example

An [indoor hue light](https://automate-home.readthedocs.io/en/latest/appliances.html#lightindoorhue) on a LIFX bulb:
an input performer reads the bulb's state, so a change made from the
LIFX app is seen too; the main performer sends it its colour and
brightness when they change.

```yaml
- kind: appliance
  name: "bedroom light"
  type: light.indoor.hue
  collection: Lights
  events: []

- kind: performer
  name: "bedroom light state"
  role: input
  for appliance: "bedroom light"
  commands: []
  triggers:
    - !lifx_plugin.trigger.State
      addresses: [["192.168.1.45", 56700]]
      events: []

- kind: performer
  name: "bedroom light colour"
  role: main
  for appliance: "bedroom light"
  commands:
    - !lifx_plugin.command.SetColorChanged
      addresses: [["192.168.1.45", 56700]]
  triggers: []
```

## Commands and roles

The main performer runs on every change of the appliance, so it takes the
commands that send only what changed: `SetColorChanged` (the colour, when
it changes or the bulb turns on) and `SetWaveformChanged` (the waveform,
when it changes or the light starts showing). `SetColor` (while on) and
`SetWaveform` (while showing) send every time they run: use them in an
action performer, e.g. to send the values again once a bulb has booted
([Designing performers](https://automate-home.readthedocs.io/en/latest/concepts/designing_performers.html)).

## Documentation

- [Performers](https://automate-home.readthedocs.io/en/latest/concepts/wiring.html#performers): how protocol
  triggers and commands connect devices to appliances
- [Appliance reference](https://automate-home.readthedocs.io/en/latest/appliances.html): every appliance type, its
  events and its states
- [automate-lifx-plugin](https://automate-lifx-plugin.readthedocs.io/en/latest/):
  every LIFX trigger and command

## Contributing

Pull requests are welcome! Read [CONTRIBUTING.md](CONTRIBUTING.md) first: contributors accept the [Contributor License Agreement](https://github.com/majamassarini/automate-home/blob/main/CLA.md) once, by ticking a box in their first pull request.

## License

automate-lifx-plugin is free software, licensed under the GNU Affero General Public License v3 (`AGPL-3.0-only`, see [LICENSE](LICENSE)). If you run a modified version for other people, for example as a service, you must offer them its source code. Versions published before this change keep their earlier license (MIT).

It is also available under a **commercial license**, for those who can't meet the AGPL's terms: contact the maintainer, Maja Massarini, through a GitHub issue.

The project follows the [REUSE](https://reuse.software) specification: every Python file starts with an SPDX header with the year it was created, and `REUSE.toml` covers the files that can't carry one.
