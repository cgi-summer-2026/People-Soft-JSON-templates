# Expense Templates v1

Generated from the real PeopleSoft portal mapping captured on 2026-06-05.

These files are for the phone/web receipt workflow. They describe the JSON shape a user should confirm after scanning a receipt, and they keep the portal automation hints beside each field.

## Structure

- `index.json` lists all 49 expense type templates.
- `fragments.json` defines shared/static fields and extension fragments.
- `templates/*.json` contains one template per expense type.
- `options/*.json` contains option lists captured from the portal, including currencies and locations.

Each expense template has two main sections:

- `staticSection`: fields present for every mapped expense type.
- `variableSection`: fields/actions that differ by expense type, such as carbon, mileage, hotel, or attendees.

## Accuracy Notes

- Field shape, selectors, static options, currencies, locations, Hotel wizard, Quick-Fill, attachments, and Meals attendees are captured from the logged-in portal.
- Required flags are based on visible PeopleSoft required hints and field-shape mapping. Final server-side validation messages are not fully captured yet.
- Carbon Emission Type lookup options are not captured yet; the field and prompt selector are captured.
- No save, upload, delete, or final submit action was performed while creating these mappings.

## Templates

| Expense Type | File | Variable fragments | Required fields |
| --- | --- | --- | ---: |
| Advertise. & Marketing Exp | `templates/advertise-and-marketing-exp.json` | none | 14 |
| Airfare | `templates/airfare.json` | carbonExtension | 15 |
| Airfare International | `templates/airfare-international.json` | carbonExtension | 15 |
| Airfare to and in US | `templates/airfare-to-and-in-us.json` | carbonExtension | 15 |
| Annual medical exam executive | `templates/annual-medical-exam-executive.json` | none | 14 |
| Books / Magazines | `templates/books-magazines.json` | none | 14 |
| Canadian KM Adjustment | `templates/canadian-km-adjustment.json` | carbonExtension, mileageExtension | 16 |
| Car Rental | `templates/car-rental.json` | carbonExtension | 15 |
| Car Rental < 30 days | `templates/car-rental-30-days.json` | carbonExtension | 15 |
| Catering (Billable) | `templates/catering-billable.json` | none | 14 |
| Catering (Non Billable) | `templates/catering-non-billable.json` | none | 14 |
| Company Car Exp No Fuel | `templates/company-car-exp-no-fuel.json` | none | 14 |
| Donations | `templates/donations.json` | none | 14 |
| Dues & Subscriptions | `templates/dues-and-subscriptions.json` | none | 14 |
| Entertainment (Billable) | `templates/entertainment-billable.json` | none | 14 |
| Entertainment - Client | `templates/entertainment-client.json` | none | 14 |
| Exhibitions, Conferences | `templates/exhibitions-conferences.json` | none | 14 |
| Expense Allowance | `templates/expense-allowance.json` | none | 14 |
| Freight | `templates/freight.json` | none | 14 |
| Fuel | `templates/fuel.json` | carbonExtension | 15 |
| Fuel Allowance | `templates/fuel-allowance.json` | carbonExtension | 15 |
| Gifts Internal | `templates/gifts-internal.json` | none | 14 |
| Gifts Internal No VAT | `templates/gifts-internal-no-vat.json` | none | 14 |
| Hotel/Lodging | `templates/hotel-lodging.json` | hotelExtension | 15 |
| KM / Mileage | `templates/km-mileage.json` | carbonExtension, mileageExtension | 16 |
| Land Transportation | `templates/land-transportation.json` | carbonExtension | 15 |
| Laundry | `templates/laundry.json` | none | 14 |
| Lodging Allowance | `templates/lodging-allowance.json` | none | 14 |
| Market Research | `templates/market-research.json` | none | 14 |
| Meals | `templates/meals.json` | attendeesExtension | 14 |
| Meals Allowance (Billable) | `templates/meals-allowance-billable.json` | none | 14 |
| Meals Allowance (not Bill) | `templates/meals-allowance-not-bill.json` | none | 14 |
| Meals- Billable | `templates/meals-billable.json` | attendeesExtension | 14 |
| Medical Services | `templates/medical-services.json` | none | 14 |
| Membership | `templates/membership.json` | none | 14 |
| Mtng, Entrtnmnt, Evnt - Int | `templates/mtng-entrtnmnt-evnt-int.json` | none | 14 |
| Other Partner Exp. No VAT | `templates/other-partner-exp-no-vat.json` | none | 14 |
| Other Partner Expenses | `templates/other-partner-expenses.json` | none | 14 |
| Pantry items | `templates/pantry-items.json` | none | 14 |
| Parking | `templates/parking.json` | none | 14 |
| Postal charges | `templates/postal-charges.json` | none | 14 |
| Print Management Services | `templates/print-management-services.json` | none | 14 |
| Professional Exam Fees | `templates/professional-exam-fees.json` | none | 14 |
| Public Transport Allowance | `templates/public-transport-allowance.json` | carbonExtension | 15 |
| Sponsorship | `templates/sponsorship.json` | none | 14 |
| Telecom Expense | `templates/telecom-expense.json` | none | 14 |
| Toll fees | `templates/toll-fees.json` | none | 14 |
| Training | `templates/training.json` | none | 14 |
| Utilities | `templates/utilities.json` | none | 14 |
