# 🪇 Awesome Rattle [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

<a href="https://github.com/anthropics/rattle"><img align="right" width="104" height="104" src="media/rattle.svg" alt="A coiled rattlesnake with a check mark on its back"></a>

> A Rust-like systems language that lets you state what a program must do and prove it with AnTT.

**New to Rattle?** Follow one function from [the code for `max`](https://github.com/anthropics/rattle/blob/main/rattle/tests/programs/separate/a/src/lib.rt#L24-L29) to [its specification](https://github.com/anthropics/rattle/blob/main/rattle/tests/programs/separate/a/specs/Lib.antt) and [its proof](https://github.com/anthropics/rattle/blob/main/rattle/tests/programs/separate/a/proofs/Lib.antt#L21-L22). The proof splits on the same comparison as the code.

[Suggest a project](https://github.com/rattlelang/awesome-rattle/issues/new?template=project.yml) · [Report a correction](https://github.com/rattlelang/awesome-rattle/issues/new?template=correction.yml) · [Join Discord](https://discord.gg/c6Ap8GQkFA)

## Contents

- [Language and proofs](#language-and-proofs)
- [Hands-on learning](#hands-on-learning)
- [Development tools](#development-tools)
- [Contract review](#contract-review)
- [Worked examples](#worked-examples)
- [Systems and libraries](#systems-and-libraries)

## Language and proofs

Rattle is an unmaintained research preview. This independent list highlights code worth studying. Inclusion does not certify a project’s proofs or its suitability for production.

- [Rattle guide](https://github.com/anthropics/rattle/blob/main/rattle/docs/GUIDE.md) - Introduces contracts, ownership and the proof obligations behind everyday operations.
- [AnTT primer](https://github.com/anthropics/rattle/blob/main/antt/docs/primer.md) - Explains how to read a goal, write a proof term and ask a tactic to fill in a step.
- [Build instructions](https://github.com/anthropics/rattle/blob/main/rattle/README.md) - Walks through bootstrapping the compiler on x86-64 Linux.
- [Threat model](https://github.com/anthropics/rattle/blob/main/rattle/docs/THREAT_MODEL.md) - Identifies trusted components, machine assumptions and known gaps in the guarantees.

## Hands-on learning

- [Rattle Playground](https://github.com/mikamika06/rattle-playground) - Browser editor that shows compiler messages and open proof goals alongside program output.
- [Rattle Workshop](https://github.com/pete-builds/rattle-workshop) - Container setup for building the compiler once and reusing it across exercises.
- [Rattlings](https://github.com/fkodom/rattlings) - Short exercises that progress from reading functions to completing proofs.

## Development tools

- [hiss](https://github.com/mikamika06/hiss) - Command-line tool for building, testing and proving crates in a workspace.
- [rattle-mac](https://github.com/saadfikri/rattle-mac) - Native macOS Apple Silicon toolchain with pre-compiled stdlib and 1.1s builds, no Docker or Rosetta needed.
- [rattle-mac VS Code](https://marketplace.visualstudio.com/items?itemName=saadfikri.rattle-mac) - Syntax highlighting, inline diagnostics, snippets, and one-click build/run for Rattle on macOS.
- [rattle-fmt](https://github.com/saadfikri/rattle-fmt) - Code formatter that normalises indentation, contract clauses and whitespace across Rattle source files.
- [rattle-proof-coverage](https://github.com/saadfikri/rattle-proof-coverage) - Scans functions for requires and ensures contracts and generates a shields.io badge showing the proved fraction.
- [rattlekit](https://github.com/ohernandezdev/rattlekit) - Language server that places open proof goals next to the source lines that produced them.

## Contract review

What happens when the implementation and its specification share the same mistake?

- [Guarantee Lab](https://github.com/trapperl/guarantee-lab) - Checks a function and its contract against an independent policy over all pairs of byte inputs.
- [rattle-audit](https://github.com/dhruvildarji/rattle-audit) - Mutates implementations to reveal which incorrect versions still satisfy the contract.
- [Rattle Contract Review](https://github.com/TheTradoor/rattle-contract-review) - Compares contracts across Git revisions and follows symlinks that can hide changes from a directory diff.

## Worked examples

- [proven-fizzbuzz](https://github.com/g-br-l/proven-fizzbuzz) - Uses two rolling counters to implement a specification stated in terms of divisibility.
- [rattle-automata](https://github.com/aarondcarr/rattle-automata) - Pairs a cellular automaton with a tiny compiler whose proof connects source programs to stack machine execution.
- [Rattletoads](https://github.com/sadovsky/rattletoads) - NES emulator in progress, starting with proofs for CPU loads and register transfers.

## Systems and libraries

- [llm.rattle](https://github.com/bruce3401/llm.rattle) - Language model inference engine with a separate proof of the exact sum computed by its AVX-512 integer dot product.
- [QEDB](https://github.com/relationalproof/qedb) - Experimental SQL database that documents which parts of its storage engine have checked contracts.
- [rattle-png](https://github.com/image-rt/rattle-png) - PNG codec with proofs that all five scanline filters can be reversed.
- [RattleWire](https://github.com/relationalproof/RattleWire) - HTTP and WebSocket library with examples of using the same handlers in a server or an existing event loop.

## Contributing

Read the [selection criteria and submission guide](CONTRIBUTING.md). Tell us which file to read first and what makes it worth studying.
