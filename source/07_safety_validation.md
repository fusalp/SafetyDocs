# Safety Validation

## Purpose

This chapter defines the validation criteria, validation strategy, validation
environment and validation results for the Technical Safety Concept.

## Validation Strategy

The Technical Safety Concept shall be validated using a combination of:

- review,
- requirements analysis,
- architecture analysis,
- timing analysis,
- integration testing,
- system testing,
- fault injection,
- traceability analysis.

## Validation Criteria

The TSC is considered valid when:

- all allocated Functional Safety Requirements are covered,
- every Technical Safety Requirement has an identified parent,
- every Technical Safety Requirement has an allocation,
- safety mechanisms are defined,
- timing constraints satisfy the allocated FTTI,
- safe-state behavior is deterministic,
- verification methods are assigned,
- no unresolved critical safety findings remain.

## Validation Environment

The validation environment includes:

- representative hardware platform,
- production-intent operating system,
- production-intent communication stack,
- application supervision framework,
- Safety Manager,
- diagnostic interface,
- fault injection capability,
- CAN or Ethernet monitoring tools.

## Verification Items

### VER_PC_001 — Verify Incorrect Execution Detection

**Method:** Analysis and fault injection  
**Verifies:** TSR_PC_001  

**Purpose**

Confirm that incorrect application execution is detected and mitigated within
160 ms.

**Acceptance Criteria**

The total measured detection and mitigation time shall not exceed 160 ms.

**Test Conditions**

- corrupted application state,
- missed heartbeat,
- execution delay,
- memory protection violation,
- injected hardware error.

**Expected Result**

The faulty application is isolated and communication is inhibited.

### VER_PC_002 — Verify Fail-Silent Communication

**Method:** Integration test and fault injection  
**Verifies:** TSR_PC_002  

**Purpose**

Confirm that faulty data is not published after a fault mitigation request.

**Acceptance Criteria**

External publication shall be blocked within 10 ms after the communication
inhibition request.

**Expected Result**

No affected frame or Ethernet message is transmitted after the mitigation
deadline.

### VER_PC_003 — Verify Reset Escalation

**Method:** System test and fault injection  
**Verifies:** TSR_PC_003  

**Purpose**

Confirm that an unrecoverable fault triggers reset or equivalent external
mitigation.

**Acceptance Criteria**

The Safety Manager shall request reset when local containment cannot be
guaranteed.

## Validation Results

### VER_PC_001 Result

**Status:** Not executed  
**Evidence:** TBD  
**Finding:** TBD  

### VER_PC_002 Result

**Status:** Not executed  
**Evidence:** TBD  
**Finding:** TBD  

### VER_PC_003 Result

**Status:** Not executed  
**Evidence:** TBD  
**Finding:** TBD  

## Deviations and Open Findings

The following items remain open:

- final measurement of communication inhibition time,
- confirmation of watchdog independence,
- final validation of reset escalation,
- confirmation of multi-core fault containment.

## Validation Conclusion

The Technical Safety Concept is considered suitable for implementation when:

- all validation items have passed,
- open findings are closed or accepted,
- residual risks are documented,
- the Functional Safety Manager approves the release.

## Review Checklist

- [ ] Validation criteria are measurable.
- [ ] Each TSR has a verification item.
- [ ] Acceptance criteria are defined.
- [ ] Validation environment is representative.
- [ ] Results are recorded.
- [ ] Deviations and findings are documented.
- [ ] Validation conclusion is approved.