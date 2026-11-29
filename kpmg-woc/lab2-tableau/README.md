# Lab 2 Tableau evidence

The original workbook includes both Superstore practice and the WOC dashboard. Its data paths point to the author's Mac. Keep original_lab2.twb as source evidence.

Part2_WOC_Dashboard.twbx is a WOC-only portability candidate created during final integration. The existing WOC worksheets and dashboard XML were retained, unrelated Superstore sheets removed, and the CSV connection converted to a packaged Excel source with the same data. XML and ZIP structure were checked. Tableau Desktop is unavailable here, so Ivy must open it, confirm all three views and values, and use Save As to make the final packaged workbook. If it prompts for data, point it to ../data/woc_track_b_support.csv or the included Data/WOC_Support.xlsx, then save again.

Tableau_Original_Embedded_Preview.png is the genuine 384-pixel preview stored inside the supplied workbook. It is too small for a final projected slide. WOC_Dashboard_Reconstructed.png is a new high-resolution reconstruction from the CSV, not a Tableau export. It shows all required fields, including the complete topic and waiver distribution. The deck includes the genuine preview and an editable channel comparison. Replace the preview with an actual high-resolution Tableau export before presentation.

The two original CSV uploads have identical hashes. The Global Superstore practice file is outside the WOC final scope and is not included in the public project folder.

## Tableau verification (Ivy, November 29)

Ivy opened the WOC workbook in Tableau Desktop and confirmed all three required views and values:

- Ticket volume by channel: Email 316, Phone 244, Instagram DM 167, Web Form 73 (total 800).
- Average resolution time by channel: Instagram DM 24.61 h, Email 23.56 h, Phone 2.06 h, Web Form 2.05 h.
- Ticket volume by topic, colored by fee-waiver status: Rental Availability 329 (largest), Class Registration 166, Gear Recommendation 118, Repair Status 74, Late Fee Dispute 113 (67 waived, 46 not waived).

New image files:

- Tableau_Sheet_Channel_Volume.png, Tableau_Sheet_Resolution_by_Channel.png and Tableau_Sheet_Topic_Fee_Waiver.png are screenshots of each worksheet taken from Tableau Desktop.
- WOC_Dashboard_Screenshot.png stacks those three Tableau screenshots into one high-resolution image (1882 x 2022 px). It replaces the 384-pixel embedded preview and the reconstructed PNG for the presentation.
