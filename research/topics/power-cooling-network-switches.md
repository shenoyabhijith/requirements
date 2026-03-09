# Topic Brief: Power and Cooling for Network Switches

## Why It Matters

Network switches in AI clusters consume significant power — primarily from optics
(~70% of network power). At 800G densities, per-switch power can reach 2,500 W or
more, and rack-level power density for GPU infrastructure can exceed 100 kW,
demanding liquid cooling and careful environmental monitoring.

## Core Design Elements

- Switch ASIC power: 51.2 Tbps ASICs consume ~500 W; 102.4 Tbps next-generation
  ASICs on 3nm process improve pJ/bit efficiency
- Optics power: 800G OSFP transceivers draw 14–18 W per module; a fully populated
  64-port 800G switch consumes 1,800–2,300 W in optics alone
- Total system power (ASIC + optics + fans): 1,500–2,500 W for 51.2T switches;
  3,000–4,000 W+ for 102.4T switches
- Liquid cooling (direct-to-chip cold plates) is becoming the standard for
  switches at 800G+ densities; air cooling approaches thermal limits
- Coolant Distribution Units (CDUs): row-based, delivering up to 250 kW per rack
- PUE targets: < 1.2 for modern AI datacenters, < 1.1 with liquid cooling
- Co-packaged optics (CPO) on next-generation ASICs aims to reduce optics power

## Requirement Angles Students Can Write

- maximum power consumption per switch (including optics at full population)
- air-cooled vs. liquid-cooled switch support requirements
- rack power density limits and cooling capacity per rack
- environmental monitoring thresholds (inlet temperature, humidity, airflow)
- power redundancy (N+1 power supplies per switch)
- energy efficiency metrics (watts per Gbps or pJ/bit)
- sustainability and PUE targets

## Common Mistakes

- specifying switch power without accounting for optics — optics dominate
- ignoring liquid cooling requirements when planning for 800G+ density
- setting power budgets based on current 400G hardware without headroom for
  800G/1.6T upgrades
- omitting environmental monitoring from the power and cooling specification

## Categories Most Affected

- `14-power-cooling`
- `13-cabling-optics`
- `04-switching-fabric`

## Standards and References

- IEEE 802.3df-2024 (800GbE)
- OCP Open Rack V3.1 (mechanical and power specifications)
- ASHRAE TC 9.9 (thermal guidelines for data processing environments)
- EN 50600 (datacenter facilities and infrastructure)
