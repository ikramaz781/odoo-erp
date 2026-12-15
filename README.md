# Odoo ERP: Company Modules

Custom Odoo 19 (Community) modules for a company ERP, built step by step.

## Modules

| Module | Description | Status |
|---|---|---|
| `company_hr` | Base HR customizations: extra employee fields (code, hire date) | Done |
| `company_hr_onboarding` | Library of onboarding steps, applied automatically to new employees | Done |
| `company_hr_leave` | Reason and manager note on leave requests (extends Time Off) | Done |
| Recruitment, CRM, inventory, finance | Planned | |

## Requirements

- Odoo 19.0 Community
- Python 3.11, PostgreSQL 16

## Installation

1. Clone this repository next to your Odoo source.
2. Add its path to `addons_path` in your `odoo.conf`.
3. Install a module: `python odoo-bin -c odoo.conf -d <db> -i company_hr`

## Author

Ikram Aziz