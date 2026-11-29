# Dataset and measurement definitions

The two uploaded WOC CSV files are byte-identical. The repository keeps one canonical copy. It contains 800 unique Ticket_ID values from January 1 through June 30, 2026.

| Field | Meaning and handling |
|---|---|
| Ticket_ID | Unique support interaction identifier |
| Date_Received | Received timestamp. Timezone is unspecified |
| Channel | Email, Phone, Instagram DM, or Web Form |
| Topic | Rental Availability, Class Registration, Gear Recommendation, Late Fee Dispute, or Repair Status |
| Resolution_Time_Hours | Elapsed resolution time in hours. It is not first-response time or staff labor time |
| Fee_Waived | Yes or No for 113 disputes. Literal N/A for 687 other tickets means not applicable, not a denied waiver |
| Customer_Satisfaction_Score | Score on 1 to 5 scale. Blank for 238 tickets. Mean uses 562 nonblank records |

No location, employee, first-response timestamp, active handling time, ticket status, repeat-contact identifier, image, or detailed resolution-outcome field exists. Do not claim peak-weekend effects, causation, location differences, deflection, staffing savings, AI accuracy, or revenue impact from this file.

The mean satisfaction score is about 3.00/5. Missing scores account for 29.75% of tickets and may bias interpretation. Channel/topic mix and staffing could explain differences in resolution time. No causal comparison or hypothesis test was performed. Fee waivers occurred in 67/113 disputes (59.29%), but policy correctness cannot be assessed without eligibility and decision context.
