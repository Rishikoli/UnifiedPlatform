# UnifiedPlatform Detailed Database Schema

This document provides the exhaustive, column-level data dictionary mapping the **Police_FIR_ER_Diagram** (and AdversaryIQ Cyber extensions) into the **Catalyst Data Store**.

---

## 1. Core Principles
- **Catalyst Data Store**: We use this as our primary relational database. It is highly scalable and natively integrates with Catalyst Signals (for event-driven triggers like new FIR ingestion) and Catalyst QuickML.
- **Open Knowledge Format (OKF) Graph**: Complex many-to-many relationships (used by the Case Linkage Unit) and legal code mappings (used by the Crime Analytics Agent) are modeled as deterministic JSON-LD / RDF structures stored within Catalyst NoSQL or specialized Data Store tables, entirely replacing probabilistic Vector RAG.

---

## PART 1: SentryFIR (Police Domain)
*Directly maps to the official Police FIR ER Diagram.*

### 1. `CaseMaster` (Central FIR Table)
The core table representing a registered First Information Report.
| Column Name | Type | Key | Description |
| :--- | :--- | :--- | :--- |
| `CaseMasterID` | INT | PK | Unique identifier for the FIR |
| `FIRNumber` | VARCHAR | | Official FIR registration string |
| `DateReported` | DATETIME | | Date and time the FIR was lodged |
| `CaseCategoryID` | INT | FK | Maps to `CaseCategory` (e.g., FIR, UDR) |
| `GravityOffenceID` | INT | FK | Maps to `GravityOffence` (e.g., Heinous, Non-Heinous) |
| `PolicePersonID` | INT | FK | Maps to `Employee` (The registering officer) |
| `CrimeMajorHeadID` | INT | FK | Maps to `CrimeHead` |
| `CrimeMinorHeadID` | INT | FK | Maps to `CrimeHead` |
| `CaseStatusID` | INT | FK | Maps to `CaseStatusMaster` (Active, Closed, Court) |
| `CourtID` | INT | FK | Maps to `Court` (Jurisdictional court) |
| `CompositeRiskScore` | INT | | *AI-Generated*: Risk score from 0-100 |
| `TribunalStatus` | VARCHAR | | *AI-Generated*: HITL state (e.g., PENDING_REVIEW) |

### 2. `Employee` (Police Personnel & RBAC)
| Column Name | Type | Key | Description |
| :--- | :--- | :--- | :--- |
| `EmployeeID` | INT | PK | Unique identifier for the police employee |
| `DistrictID` | INT | FK | Maps to `District` |
| `UnitID` | INT | FK | Maps to `Unit` (Police Station) |
| `RankID` | INT | FK | Maps to `Rank` |
| `DesignationID`| INT | FK | Maps to `Designation` (e.g., SHO, Investigating Officer) |
| `KGID` | VARCHAR | | Karnataka Government ID (unique employee number) |
| `FirstName` | VARCHAR | | First name of the employee |
| `EmployeeDOB` | DATE | | Date of birth |
| `GenderID` | INT | | Gender lookup |
| `BloodGroupID` | INT | | Blood group lookup |
| `AppointmentDate`| DATE | | Date of appointment to service |

### 3. `Rank` & `Designation`
**Rank Table**
| Column Name | Type | Key | Description |
| :--- | :--- | :--- | :--- |
| `RankID` | INT | PK | Unique identifier for rank |
| `RankName` | VARCHAR | | Name (e.g., Constable, Inspector, DSP) |
| `Hierarchy` | INT | | Rank hierarchy level (lower = higher rank) |
| `Active` | BIT | | 1=Active, 0=Inactive |

**Designation Table**
| Column Name | Type | Key | Description |
| :--- | :--- | :--- | :--- |
| `DesignationID` | INT | PK | Unique identifier for designation |
| `DesignationName` | VARCHAR | | Name (e.g., Investigating Officer, SHO) |
| `SortOrder` | INT | | Display sort order |

### 4. Categorization Lookup Tables
**CaseCategory**
| Column Name | Type | Key | Description |
| :--- | :--- | :--- | :--- |
| `CaseCategoryID` | INT | PK | Unique identifier |
| `LookupValue` | VARCHAR | | Category name (FIR, UDR, PAR) |

**GravityOffence**
| Column Name | Type | Key | Description |
| :--- | :--- | :--- | :--- |
| `GravityOffenceID`| INT | PK | Unique identifier |
| `LookupValue` | VARCHAR | | Gravity description (Heinous, Non-Heinous) |

### 5. `ActSectionAssociation` (Populated by Crime Analytics Agent)
| Column Name | Type | Key | Description |
| :--- | :--- | :--- | :--- |
| `AssociationID` | INT | PK | Unique identifier |
| `CaseMasterID` | INT | FK | Link to parent FIR |
| `ActCode` | VARCHAR| FK | Maps to `Act` table (e.g., IPC, BNS) |
| `SectionCode` | VARCHAR| FK | Maps to `Section` table |

### 6. Incident Details (1-to-Many with CaseMaster)
*Note: These tables contain PII and are strictly governed by the `governance/pii.py` layer.*
- **`Victim`**: CaseMasterID(FK), Name, Age, Gender, Address.
- **`Accused`**: CaseMasterID(FK), Name, Alias, Age, PhysicalMarkers.
- **`ComplainantDetails`**: CaseMasterID(FK), Name, OccupationID(FK), ReligionID(FK), CasteID(FK).
- **`ArrestSurrender`**: CaseMasterID(FK), IOID(FK), ArrestDate, ArrestDistrictId(FK), CourtID(FK).
- **`inv_arrestsurrenderaccused`** (Junction Table): Links ArrestSurrenderID to specific AccusedMasterID.
- **`Inv_OccuranceTime`** (1-to-1 with CaseMaster): CaseMasterID(FK), FromDate, ToDate, LocationDetails.

### 7. Workflow & Reporting
**`ChargesheetDetails`**
| Column Name | Type | Key | Description |
| :--- | :--- | :--- | :--- |
| `CSID` | INT | PK | Unique identifier for chargesheet |
| `CaseMasterID` | INT | FK | Link to parent FIR |
| `csdate` | DATETIME| | Date chargesheet filed |
| `cstype` | CHAR | | A->Chargesheet, B->False Case, C->Undetected |
| `PolicePersonID` | INT | FK | Officer filing the report |

---

## PART 2: AdversaryIQ (Cyber Domain)

### 1. `ThreatAlert` (Cyber Equivalent to CaseMaster)
| Column Name | Type | Key | Description |
| :--- | :--- | :--- | :--- |
| `AlertID` | BIGINT | PK | Unique identifier for SIEM alert |
| `SourceSIEM` | VARCHAR | | Originating system (e.g., Splunk, Sentinel) |
| `Timestamp` | DATETIME| | When the alert fired |
| `Severity` | VARCHAR | | Vendor-provided severity |
| `CompositeRiskScore`| INT | | *AI-Generated*: Risk score from 0-100 |
| `TribunalStatus` | VARCHAR | | *AI-Generated*: HITL state |

### 2. `IndicatorOfCompromise` (IOC)
| Column Name | Type | Key | Description |
| :--- | :--- | :--- | :--- |
| `IocID` | BIGINT | PK | Unique identifier |
| `AlertID` | BIGINT | FK | Link to parent ThreatAlert |
| `IocType` | VARCHAR | | IP, Domain, MD5, SHA256 |
| `IocValue` | VARCHAR | | The actual string value |
| `ThreatConfidence`| INT | | Confidence score populated by Signature Intelligence Unit |

---

## PART 3: Open Knowledge Format (OKF) Linkage Graph
While the relational tables above reside in the **Catalyst Data Store**, the **Case Linkage Unit (CLU)** requires an OKF graph schema to traverse. As data is ingested, it is mirrored as JSON-LD/RDF entities:

- `(p:Person {name, phone, kgid})`
- `(v:Vehicle {registration, make, model})`
- `(c:Case {case_id, category})`
- `(a:CyberArtifact {type, value})`
- `(l:LegalCode {act_name, section, description})`  *(e.g., BNS or IPC codes)*
- `(act:Action {name})` *(e.g., "Theft", "Assault")*

**Example Edges:**
- `(p:Person)-[:ACCUSED_IN]->(c:Case)`
- `(p:Person)-[:OWNS]->(v:Vehicle)`
- `(v:Vehicle)-[:INVOLVED_IN]->(c:Case)`
- `(act:Action)-[:VIOLATES]->(l:LegalCode)`
- `(c:Case)-[:CONTAINS_ACTION]->(act:Action)`
