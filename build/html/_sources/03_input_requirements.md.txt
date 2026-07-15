# Input Requirements

## Purpose

This chapter identifies the safety-related inputs used to develop the
Technical Safety Concept.

It establishes the baseline for deriving the Technical Safety Requirements
and the technical safety solution.

## Functional Safety Requirements

### FSR_PC_001 — Prevent Publication of Faulty Data

**ASIL:** ASIL B  
**Status:** Approved  
**Source:** Functional Safety Concept  

**Purpose**

Prevent incorrect application execution from causing corrupted or invalid
safety-related data to propagate to external vehicle interfaces.

**Requirement**

The Product Capability shall ensure that faulty software execution does not
result in the publication of incorrect safety-related data.

**Allocated to**

- High Performance Execution Environment,
- Safety Manager,
- Communication Services.

## External Safety Requirements

### EXT_PC_001 — External Watchdog Availability

The platform shall provide an independent watchdog capable of triggering
processor reset or external communication isolation.

### EXT_PC_002 — Hardware Error Reporting

The hardware platform shall report safety-related hardware errors to the
Safety Manager.

### EXT_PC_003 — Safe Communication Support

The communication platform shall support safety-related data protection,
including sequence monitoring, data integrity protection and timeout
monitoring where required.

## Design Constraints

The following design constraints apply:

- HPA and HPB use the existing hardware platform.
- Safety-related applications execute within the platform execution environment.
- External communication is provided through the shared communication stack.
- The platform operating system provides process and memory separation.
- Hardware reset behavior is controlled by the Safety Manager.
- The Product Capability shall support fail-silent reaction.
- The minimum available supervision period is 100 ms.
- External interface isolation shall be deterministic.

## Assumptions and Dependencies

### ASM_PC_001 — MPU Availability

The operating system provides a correctly configured Memory Protection Unit.

### ASM_PC_002 — ECC Availability

Safety-related memories use ECC or equivalent diagnostic mechanisms.

### ASM_PC_003 — Watchdog Independence

The watchdog is sufficiently independent from the supervised execution path.

### ASM_PC_004 — Communication Isolation

The Communication Services can block publication of data from a faulty
application.

### ASM_PC_005 — Safety Manager Priority

The Safety Manager executes with sufficient priority to perform fault handling
within the allocated FTTI.

## Input Requirement Summary

The Technical Safety Concept is based on:

- 1 Functional Safety Requirement,
- 3 external safety requirements,
- 6 design constraints,
- 5 assumptions.

## Review Checklist

- [ ] All allocated Functional Safety Requirements are included.
- [ ] External safety requirements are identified.
- [ ] Design constraints are complete.
- [ ] Assumptions are justified and traceable.
- [ ] Requirement sources and baselines are identified.