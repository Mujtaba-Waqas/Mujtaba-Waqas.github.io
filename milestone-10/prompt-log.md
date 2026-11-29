# WOC Connect — AI Prompt Log

**Project:** IS 3060 KPMG Group Project — B6 Vibe-Coded Prototype Demonstration  
**AI tool:** ChatGPT  
**Final prototype:** WOC Connect Version 2.0

## 1. Planning the prototype

**Development instructions (summary):** I wanted to create a customer support prototype that combines inquiries from different communication channels. I clarified that this was for our group presentation, not a repeat of Lab 7. The prototype needed to support our recommendation of a shared CRM, approved FAQs, and staff-reviewed AI drafts.

**Result:** We decided to build a shared customer support dashboard with a unified inbox, response assistant, FAQ library, and human review workflow.

## 2. Using our group's information

**Development instructions (summary):** I provided the WOC customer support dataset and FAQ document so the prototype would be based on our group's findings and the company's supplied information.

**Result:** The dashboard incorporated historical ticket volumes and average resolution times. The FAQ answers were used as the basis for simulated response drafts. Historical data was kept separate from simulated customer inquiries.

## 3. Building Version 1

**Actual prompt:**

> great lets start

**Result:** ChatGPT created the first HTML prototype with a forest-green and cream design, a dashboard, a shared inbox, automatic ticket classification, FAQ-based drafts, and staff review. I opened the webpage and tested its functionality.

**My feedback:**

> it all seems to be working good

## 4. Evaluating improvements

**Actual prompt:**

> i think it looks good already, can you explain what were gonna be adding, i dont know if its necessary

**Result:** ChatGPT explained the proposed features and how they could support our recommendation. I wanted to understand the business value of the changes before adding them. I was satisfied with the original visual design.

## 5. Refining Version 2

**Actual prompt:**

> okay im fine with adding EVERYTHING you said the first time! lets refine this prototype. i liket he colors and everything

**Result:** The refined prototype retained the original design and added the following improvements:

- Digital-channel priority queue to help staff identify waiting email and Instagram inquiries.
- FAQ source attribution to show where suggested answers come from.
- Timestamped activity history to demonstrate human review and accountability.
- Custom customer inquiries for testing different messages.
- Local browser storage to retain demonstration tickets after refreshing.
- Reset functionality to prepare for a new demonstration.

## 6. Final testing

I tested the six improvements using the testing checklist and marked all six as completed. My final feedback was:

> looks like it looks good!

## Final outcome and limitations

The final prototype demonstrates how WOC could centralize customer inquiries, reduce repetitive work, improve response consistency, and retain human decision-making for high-risk requests. It uses rule-based classification and FAQ templates to simulate AI-assisted responses. It does not connect to real communication channels, send real customer messages, or use a live AI model. Staff roles and approval controls are simulated, and ticket storage is local to the browser.

This log includes verbatim prompts from the visible development conversation and clearly labeled summaries of the earlier planning stages. It is a selected development log, not a complete chat transcript.
