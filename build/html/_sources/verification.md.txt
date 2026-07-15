# Verification

## Verification Strategy

The Technical Safety Requirements shall be verified by:

- Review
- Analysis
- Unit test
- Integration test
- Fault injection

## Verification Items

:::{verification} Verify incorrect SW execution detection
:id: VER_PC_001
:status: approved
:verification_method: Analysis
:verified_by: TSR_PC_001
:hide:

Timing analysis confirms detection time below 160 ms.
:::

:::{verification} Verify fail-silent communication
:id: VER_PC_002
:status: approved
:verification_method: Integration test
:verified_by: TSR_PC_002
:hide:

Communication is blocked after fault detection.
:::

## Verification Item List

```{needlist}
:filter: type == "verification"
:show_status:
```