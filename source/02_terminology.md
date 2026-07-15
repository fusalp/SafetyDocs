# Terminology

## Abbreviations

**ASIL**  
Automotive Safety Integrity Level

**DC**  
Diagnostic Coverage

**E2E**  
End-to-End Protection

**FCR**  
Fault Containment Region

**FDTI**  
Fault Detection Time Interval

**FFI**  
Freedom From Interference

**FHTI**  
Fault Handling Time Interval

**FSR**  
Functional Safety Requirement

**FTTI**  
Fault Tolerant Time Interval

**HPA**  
High Performance Architecture A

**HPB**  
High Performance Architecture B

**HPEE**  
High Performance Execution Environment

**MPU**  
Memory Protection Unit

**SM**  
Safety Mechanism

**TSC**  
Technical Safety Concept

**TSR**  
Technical Safety Requirement

**V&V**  
Verification and Validation

## Definitions

### Product Capability

A reusable product-level capability that provides technical functionality
and safety-relevant services to one or more vehicle functions or system
applications.

### Safe State

A system state in which the allocated safety goals are not violated.

For this Product Capability, the principal safe state is fail silent,
unless a requirement explicitly defines degraded or fail-operational behavior.

### Degraded State

A controlled operating state with reduced functionality while the safety goals
remain satisfied.

### Incorrect Software Execution

A condition in which software continues to execute, but the produced result
does not correspond to the nominal intended behavior.

Examples include:

- RAM corruption,
- instruction corruption,
- incorrect control flow,
- unintended memory overwrite,
- stale or inconsistent application data.

### Fail Silent

A safety reaction in which the affected element prevents potentially faulty
data or control output from being published to external interfaces.

### Fault Containment Region

An architectural region designed to prevent faults from propagating beyond
a defined boundary.

## Concepts

### Identification of Requirements

Requirements use the following identification convention:

```text
FSR_PC_NNN
TSR_PC_NNN
SM_PC_NNN
VER_PC_NNN
ASM_PC_NNN