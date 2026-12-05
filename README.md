# All The Armies — Java Edition Port

Target: Minecraft Java Edition 26.2 + Fabric.

This repository is a Java Edition rewrite of the supplied All The Armies V3.62 Bedrock add-on. It is not a renamed add-on: Bedrock entity definitions, Script API behavior, render controllers, geometry, animations, loot tables, and structure files must be translated to Java/Fabric equivalents.

## Source inventory inspected

- 212 Bedrock entity definitions
- 117 item definitions
- 710 loot-table JSON files
- 231 Bedrock structure files
- 14 JavaScript behavior scripts
- 714 PNG textures
- Custom faction combat AI, summoning rods, cannons, portals, ships, dogs, formations, diplomacy, and army management

The main behavior systems are concentrated in scripts/ai.js, scripts/main.js, and scripts/rods.js. The original namespace is unarmies.

## Porting order

1. Foundation: Fabric 26.2 project, Java 25, metadata, CI build.
2. Content data: migrate faction/entity identifiers, names, textures, models, and item definitions.
3. Core gameplay: summon item/menu, faction ownership, follow/hold/formation controls.
4. Combat AI: target selection, melee/ranged combat, equipment, abilities, and faction alliances.
5. Special systems: rods/cannons, portals, ships, dogs, structures, loot, and remaining menus.
6. Validation: compile, launch-test, and fix each subsystem before calling it complete.

## Build

GitHub Actions builds the project on pushes and manual workflow dispatches. The output JAR is uploaded as the All-The-Armies-Fabric-26.2 workflow artifact.

Toolchain baseline:
- Minecraft 26.2
- Java 25
- Fabric Loader 0.19.3
- Fabric API 0.161.0+26.2
- Fabric Loom 1.17 non-remapping plugin

## Current status

The repository currently contains the build scaffold and mod entrypoint. The full gameplay port is not complete yet. The inventory above describes the source scope, not features already working in Java.
