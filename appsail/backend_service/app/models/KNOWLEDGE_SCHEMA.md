# Five-Domain Open Knowledge Format (OKF) Schema

This schema defines the massive, interconnected 5-domain ontology that powers the UnifiedPlatform's deterministic AI reasoning engines (such as the Investigative Reasoning Unit).

---

## Domain 1: Crime Knowledge
Models the taxonomy of offenses and their immediate requirements.
*Root Node: `CrimeType`*

**Properties:**
- `Name`: e.g., "Vehicle Theft", "Ransomware"
- `Category`: e.g., "Property Crime", "Cyber Crime"

**Edges:**
- `(c:CrimeType)-[:REQUIRES_EVIDENCE]->(e:Evidence)`
- `(c:CrimeType)-[:PUNISHABLE_UNDER]->(l:LegalSection)` (Connects to Domain 2)
- `(c:CrimeType)-[:FOLLOWS_SOP]->(s:InvestigationStep)` (Connects to Domain 3)

---

## Domain 2: Legal Knowledge
Models the statutory laws of India (BNS, BNSS, BSA, IT Act, NDPS, POCSO, MVA).
*Root Nodes: `LegalAct` -> `LegalSection`*

**Properties (`LegalSection`):**
- `Act`: e.g., "BNS"
- `Section`: e.g., "303"
- `Description`: Exact legal text.
- `Cognizable`: Boolean
- `Bailable`: Boolean
- `Punishment`: String representation of jail time/fines.

**Edges:**
- `(l:LegalSection)-[:RELATED_TO]->(alt:LegalSection)`
- `(l:LegalSection)-[:MANDATES_PROCEDURE]->(r:ReportingProcedure)` (Connects to Domain 3)

---

## Domain 3: Investigation Knowledge
Standard Operating Procedures (SOPs) explicitly linked to Crimes and Legal requirements.
*Root Nodes: `Evidence`, `InvestigationStep`, `ReportingProcedure`*

**Properties (`InvestigationStep`):**
- `Step_ID`: e.g., "INV-VT-01"
- `Description`: e.g., "Check CCTV within 500m radius."
- `Priority`: "High", "Medium"

**Edges:**
- `(s:InvestigationStep)-[:PRODUCES]->(e:Evidence)`
- `(s:InvestigationStep)-[:EXECUTED_BY]->(r:Rank)` (Connects to Domain 5)

---

## Domain 4: Geographic Knowledge
Spatial and jurisdictional hierarchy mapping.
*Root Nodes: `State` -> `District` -> `PoliceStation` -> `Beat` -> `Hotspot`*

**Properties (`Hotspot`):**
- `Coordinates`: Lat/Long GeoJSON point.
- `Risk_Score`: 0-100 (Dynamic).
- `Primary_Crime_Type`: String.

**Edges:**
- `(h:Hotspot)-[:LOCATED_IN]->(b:Beat)`
- `(b:Beat)-[:PATROLLED_BY]->(u:Unit)` (Connects to Domain 5)
- `(h:Hotspot)-[:EXPERIENCES]->(c:CrimeType)` (Connects to Domain 1)

---

## Domain 5: Organization Knowledge
Models the hierarchy, ranks, and officers of the Police/Cyber departments.
*Root Nodes: `Hierarchy` -> `Unit` -> `Rank` -> `Designation` -> `Officer`*

**Properties (`Officer`):**
- `KGID`: Unique ID.
- `Name`: String.
- `Clearance_Level`: e.g., "CONFIDENTIAL_PII" (Used by Governance Layer).

**Edges:**
- `(o:Officer)-[:HOLDS_RANK]->(r:Rank)`
- `(o:Officer)-[:ASSIGNED_TO]->(u:Unit)`
- `(o:Officer)-[:INVESTIGATES]->(case:Case)`
