# Technical Safety Solution

## Purpose

This chapter defines the technical safety architecture and the Technical Safety
Requirements used to satisfy the allocated Functional Safety Requirements.

## Safety Architecture Overview

The safety architecture uses layered fault detection and mitigation.

The main principles are:

- prevention of fault propagation,
- independent fault supervision,
- fail-silent external behavior,
- escalation to reset when local mitigation is insufficient,
- separation of application execution and fault handling.

## Element Interaction

```{uml} diagrams/element_interaction.puml
