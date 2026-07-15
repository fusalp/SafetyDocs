# Product Capability Overview

## Purpose

This chapter describes the Product Capability that is the subject of this
Technical Safety Concept.

It defines the boundary, decomposition, external interfaces, operational modes,
safe states and fault-containment regions.

## Product Capability Description

The High Performance Core System Product Capability provides a controlled
execution environment for safety-related software applications.

The Product Capability is responsible for:

- execution of safety-related applications,
- supervision of application execution,
- detection of hardware and software faults,
- mitigation of detected faults,
- prevention of faulty external communication,
- diagnostic reporting,
- transition to safe or degraded states.

## Product Boundary

### Included Elements

The Product Capability includes:

- High Performance Execution Environment,
- Safety Manager,
- Communication Services,
- Diagnostic Services,
- Hardware Safety Services,
- software supervision services,
- fault-handling services,
- communication isolation mechanisms.

### Excluded Elements

The following elements are outside the Product Capability boundary:

- vehicle-level functions,
- vehicle sensors and actuators,
- vehicle power supply,
- external ECUs,
- backend services,
- vehicle-level fallback strategy.

## System Context

```{uml}
@startuml
!include product_context.puml
@enduml
```

## Product Decomposition

```{uml}
@startuml
!include product_decomposition.puml
@enduml
```

## External Interfaces

### Vehicle Communication Interface

**Direction:** Input and output  
**Technology:** CAN, CAN FD or Ethernet  
**Safety relevance:** Yes  

The interface carries safety-related application data and supervision
information.

### Diagnostic Interface

**Direction:** Input and output  
**Technology:** UDS or platform-specific diagnostic service  
**Safety relevance:** Yes  

The interface provides diagnostic information, fault status and recovery
commands.

### Hardware Fault Interface

**Direction:** Input  
**Technology:** Interrupt, error status register or hardware event  
**Safety relevance:** Yes  

The interface reports hardware faults to the Safety Manager.

### Watchdog Interface

**Direction:** Output  
**Safety relevance:** Yes  

The interface is used to trigger reset or external fault reaction when local
mitigation is not sufficient.

## Operational Modes

### Startup

The Product Capability performs initialization, self-test, configuration
validation and safety mechanism activation.

### Normal Operation

All required safety mechanisms are active and safety-related applications are
permitted to publish data.

### Degraded Operation

The Product Capability provides limited functionality while maintaining the
allocated safety goals.

### Safe State

Potentially faulty application data is prevented from being published.
Affected functions are disabled or isolated.

### Reset and Recovery

The Product Capability performs a controlled restart where permitted by the
safety concept.

## Safe State and Degraded States

The primary safe state is:

```text
Fail Silent
```

The safe state includes:

- blocking external publication from faulty applications,
- invalidating affected outputs,
- recording diagnostic information,
- notifying the Safety Manager,
- initiating reset if required.

A degraded state may be used only when explicitly permitted by the allocated
Functional Safety Requirement.

## Fault Containment Regions

```{uml} diagrams/fault_containment_regions.puml
```

The following Fault Containment Regions are defined:

- FCR-1: High Performance Execution Environment,
- FCR-2: Communication Services,
- FCR-3: Safety Manager,
- FCR-4: Hardware Safety Services,
- FCR-5: Diagnostic Services.

## Architectural Assumptions

- Hardware diagnostic mechanisms are enabled.
- Application memory is protected.
- The Safety Manager is sufficiently independent.
- Communication can be inhibited without uncontrolled delay.
- Safety-related fault indications are not masked by lower-priority software.
- Timing sources used for supervision are trustworthy.

## Review Checklist

- [ ] Product boundary is explicit.
- [ ] Included and excluded elements are identified.
- [ ] All external interfaces are documented.
- [ ] Operational modes are complete.
- [ ] Safe state is defined.
- [ ] Fault Containment Regions are identified.
- [ ] Diagrams are consistent with the system architecture.