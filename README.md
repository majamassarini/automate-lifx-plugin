# automate-lifx-plugin
[![Build](https://github.com/majamassarini/automate-lifx-plugin/actions/workflows/build.yml/badge.svg?branch=main)](https://github.com/majamassarini/automate-lifx-plugin/actions/workflows/build.yml)
[![codecov](https://codecov.io/gh/majamassarini/automate-lifx-plugin/branch/main/graph/badge.svg)](https://codecov.io/gh/majamassarini/automate-lifx-plugin)
[![Documentation Status](https://readthedocs.org/projects/automate-lifx-plugin/badge/?version=latest)](https://automate-lifx-plugin.readthedocs.io/en/latest/?badge=latest)

The **Lifx** plugin for the [automate-home project](https://github.com/majamassarini/automate-home).

## Yaml examples of usage

Trigger and commands for a [indoor hue light model](https://automate-home.readthedocs.io/en/latest/appliances.html#light-indoor-hue-appliance).
```yaml
- !Performer
  name: "lifx state"
  for appliance: "an indoor hue light"
  commands: []
  triggers:
    - !lifx_plugin.trigger.State
      addresses: [["172.31.10.245", 56700]]
      events: []


- !Performer
  name: "set color command"
  for appliance: "an indoor hue light"
  commands:
    - !lifx_plugin.command.SetColor { addresses: [ [ "172.31.10.245", 56700 ] ] }
  triggers: [ ]


- !Performer
  name: "start show command"
  for appliance: "an indoor hue light"
  commands:
    - !lifx_plugin.command.SetWaveform { addresses: [ [ "172.31.10.245", 56700 ] ] }
  triggers: [ ]


- !Performer
  name: "adjust lifx brightness through a knx dimming button"
  for appliance: "an indoor hue light"
  commands:
    - !lifx_plugin.command.SetColor {addresses: [["172.31.10.245", 56700]]}
  triggers:
    - !knx_plugin.trigger.dpt_control_dimming.BrightnessStep {addresses: [0x0C07]}
```

## Documentation

* [automate-home protocol commands/triggers chapter](https://automate-home.readthedocs.io/en/latest/performer.html)
* [automate-lifx-plugin documentation](https://automate-lifx-plugin.readthedocs.io/en/latest/?badge=latest)

## Contributing

Pull requests are welcome! Read [CONTRIBUTING.md](CONTRIBUTING.md) first: contributors accept the [Contributor License Agreement](https://github.com/majamassarini/automate-home/blob/main/CLA.md) once, by ticking a box in their first pull request.

## License

automate-lifx-plugin is free software, licensed under the GNU Affero General Public License v3 (`AGPL-3.0-only`, see [LICENSE](LICENSE)). If you run a modified version for other people, for example as a service, you must offer them its source code. Versions published before this change keep their earlier license (MIT).

It is also available under a **commercial license**, for those who can't meet the AGPL's terms: contact the maintainer, Maja Massarini, through a GitHub issue.

The project follows the [REUSE](https://reuse.software) specification: every Python file starts with an SPDX header with the year it was created, and `REUSE.toml` covers the files that can't carry one.
