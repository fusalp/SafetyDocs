# Input Requirement Analysis

## Purpose

This chapter analyses the input safety requirements and explains how they are
interpreted, decomposed and allocated to the Product Capability elements.

## Requirement Interpretation

FSR_PC_001 requires prevention of faulty data publication.

This requirement covers at least two classes of fault:

1. lack of application execution,
2. incorrect application execution.

Incorrect execution includes cases where the application remains active but
produces an incorrect result.

The Product Capability shall therefore provide:

- execution supervision,
- control-flow or heartbeat supervision,
- memory protection,
- hardware error reporting,
- output data invalidation,
- communication isolation,
- deterministic fault mitigation.

## Requirement Allocation

FSR_PC_001 is allocated as follows:

**High Performance Execution Environment**

- supervise application execution,
- detect missing or incorrect execution,
- isolate faulty applications.

**Safety Manager**

- collect fault indications,
- coordinate mitigation,
- request reset or safe-state transition.

**Communication Services**

- prevent faulty data publication,
- invalidate queued data,
- inhibit affected external interfaces.

**Hardware Safety Services**

- report hardware errors,
- provide ECC, watchdog and error signaling.

## Derived Technical Safety Needs

The following technical safety needs are derived:

- detection of incorrect software execution,
- detection of missing software execution,
- prevention of external publication,
- deterministic fault reaction,
- reporting of faults,
- reset escalation,
- protection against fault propagation.

## Timing Analysis

The allocated FTTI is 160 ms for faults resulting in incorrect software
execution.

The timing chain is decomposed into:

```text
Fault occurrence
  +
Fault detection time
  +
Fault communication time
  +
Fault decision time
  +
Mitigation time
  ≤
160 ms