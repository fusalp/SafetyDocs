# Technical Safety Requirements

## Functional Safety Requirements

:::{fsr} Prevent publication of faulty data
:id: FSR_PC_001
:status: approved
:asil: ASIL B
:hide:

Faulty software execution shall not result in publication of incorrect safety-related data.
:::

## Technical Safety Requirements

:::{tsr} Detect incorrect software execution
:id: TSR_PC_001
:status: approved
:asil: ASIL B
:allocation: High Performance Execution Environment
:verification_method: Analysis
:ftti: 160 ms
:derives_from: FSR_PC_001
:hide:

The execution environment shall detect incorrect software execution within 160 ms.
:::

:::{tsr} Prevent faulty communication
:id: TSR_PC_002
:status: approved
:asil: ASIL B
:allocation: Communication Services
:verification_method: Analysis
:derives_from: TSR_PC_001
:hide:

Communication shall become fail silent after fault detection.
:::

## Functional Safety Requirement List

```{needlist}
:filter: type == "fsr"
:show_status:
```

## Technical Safety Requirement List

```{needlist}
:filter: type == "tsr"
:show_status:
```