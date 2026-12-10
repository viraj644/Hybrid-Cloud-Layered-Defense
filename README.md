# Hybrid Cloud Layered Defense Blueprint

## Project overview
This repository contains an academic network-security blueprint for a simulated organization that connects an on-premises network to a cloud VPC. It demonstrates network segmentation, boundary firewall policy, IDS/IPS placement, malware defenses, and a qualitative risk assessment.

**Scope:** This is a design and learning project. It does not deploy or configure a real firewall, cloud network, IDS/IPS, or endpoint protection product.

## Repository contents
- `docs/Layered_Defense_Blueprint.docx` — editable assignment report.
- `docs/Layered_Defense_Blueprint.pdf` — PDF report for submission.
- `diagrams/hybrid_cloud_topology.png` — network diagram image.
- `diagrams/hybrid_cloud_topology.drawio` — editable diagram for diagrams.net.
- `config/network_segments.csv` — sample network segments and CIDR ranges.
- `config/firewall_rules.csv` — example boundary rules from the report.
- `config/risk_assessment.csv` — threat, likelihood, impact, and mitigation table.
- `src/firewall_rule_validator.py` — small Python CSV review utility.

## Requirements
- Python 3.8 or later.
- No third-party Python packages are required.

## Run the validator
From the repository root:

```bash
python src/firewall_rule_validator.py
```

Or provide another CSV file:

```bash
python src/firewall_rule_validator.py config/firewall_rules.csv
```

The utility checks that required columns and values are present and flags a few obvious unrestricted-rule patterns. It is a basic documentation check only; it does not prove that a firewall is secure or inspect live traffic.

## Open the editable diagram
1. Visit https://app.diagrams.net/
2. Choose **Device** when prompted.
3. Open `diagrams/hybrid_cloud_topology.drawio`.

## Example network ranges
The `10.10.x.x` and `10.20.x.x` addresses are private, illustrative ranges selected for this simulated design. They are not assigned to a real organization. Before any real deployment, confirm that ranges do not overlap with existing networks.

## Suggested submission
Submit the PDF report and share this repository URL. Keep the Word document and editable diagram in the repository as supporting files.
