# Job Order Format

<!-- SPDX-License-Identifier: MIT -->

The job order is an XML file validated against the
**BIOMASS CPF-Processor ICD** schema.

## Processor names

The job order `<Processor_Name>` element must be one of:

| Name | Use case |
|------|----------|
| `L2B_FH_P` | Generic alias |
| `L2B_FH_P_withoutFD` | No optional L2b FD input |
| `L2B_FH_P_withFD` | With optional L2b FD input |

## Required input products

| Input ID | Description |
|----------|-------------|
| `FP_FH__L2A` | L2a Forest Height product |
| `FP_TFH_L2A` | L2a Tomographic Forest Height product (alternative) |
| `AUX_PP2_FH` | AUX PP2 FH parameter file |

## Optional input products

| Input ID | Description |
|----------|-------------|
| `FP_FD__L2B` | L2b Forest Disturbance product |

## Output product

| Output ID | Description |
|-----------|-------------|
| `FP_FH__L2B` | L2b Forest Height product |
| `FP_TFH_L2B` | L2b Tomographic Forest Height product |

## Processing parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `tile_id` | String | Identifier of the tile to process |

## Annotated example

```xml
<?xml version="1.0" encoding="UTF-8"?>
<Job_Order xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
  <Processor_Configuration>
    <Processor_Name>L2B_FH_P_withoutFD</Processor_Name>
    <Processor_Version>04.40</Processor_Version>
    <Stdout_Log_Level>INFO</Stdout_Log_Level>
    <Stderr_Log_Level>ERROR</Stderr_Log_Level>
  </Processor_Configuration>
  <List_of_Tasks count="1">
    <Task>
      <Name>L2B_FH_P</Name>
      <Version>04.40</Version>
      <List_of_Inputs count="2">
        <Input>
          <Input_ID>FP_FH__L2A</Input_ID>
          <List_of_File_Names count="1">
            <File_Name>/data/input/BIOMASS_L2A_FH_20250101T000000.nc</File_Name>
          </List_of_File_Names>
        </Input>
        <Input>
          <Input_ID>AUX_PP2_FH</Input_ID>
          <List_of_File_Names count="1">
            <File_Name>/data/aux/AUX_PP2_FH.xml</File_Name>
          </List_of_File_Names>
        </Input>
      </List_of_Inputs>
      <List_of_Outputs count="1">
        <Output>
          <Output_ID>FP_FH__L2B</Output_ID>
          <Output_Dir>/data/output</Output_Dir>
          <Baseline>1</Baseline>
        </Output>
      </List_of_Outputs>
      <List_of_Proc_Parameters count="1">
        <Proc_Parameter>
          <Name>tile_id</Name>
          <Value>N00E010</Value>
        </Proc_Parameter>
      </List_of_Proc_Parameters>
      <List_of_Cfg_Files count="0"/>
    </Task>
  </List_of_Tasks>
</Job_Order>
```
