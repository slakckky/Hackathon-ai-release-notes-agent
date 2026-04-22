# Project: Release Notes SuccessFactors

## Company name and sector
- **Company name:** Agrifirm
- **Sector:** Agriculture
- **Description:** Royal Agrifirm Group is a Dutch agricultural cooperative that supplies high-quality animal feed, premixes, seeds, fertilizers and crop protection products to livestock farmers, arable farmers and horticultural businesses. In addition to products, Agrifirm offers specialist agricultural advice, R&D and data-driven digital solutions, where members are co-owners through the cooperative model and share in the profits. The company is active in Europe, Asia, Africa and South America and focuses on sustainable, innovative and circular agriculture, with attention to nitrogen and CO₂ regulations, animal welfare and traceability.

## Purpose of the agent
- The agent must automatically detect and extract new SAP SuccessFactors release notes from the site.
- The agent must then compare these release notes with the current configuration, using documentation that the agent also extracts, to determine where changes have impact.
- After making the comparison, the agent must create a PowerPoint presentation containing all changes that affect Agrifirm's system, and must show the before-and-after situation of the update.
- This PowerPoint must then be shared on ShareNet.
- Once the content is published, a notification email must be sent to the key-users.
- Once this email has been sent, the process is complete.
- It is important for the agent to log every error, then review what the error is, how it can be fixed, and subsequently resolve the error.

## Users the agent serves
- 1 IT consultant will review whether the output of the agent is of sufficient quality.

## Language
- Always respond in English.

## Tools you use
- Write code in Python to detect and extract the release notes.
- Use the SAP SuccessFactors OData to extract the documentation of the current configuration.
- Use the ShareNet API to publish the PowerPoint.
- Use Git to store the project.
- Use python-pptx to generate the PowerPoint.
- Use the Azure OpenAI API to compare and analyze the release notes against the current configuration.

## What the agent must NEVER do
- The agent may not modify the documentation of the configuration.
- The agent may not act autonomously; the IT consultant must always perform a check after a PowerPoint has been generated.
- Never send personal data of Agrifirm employees to the LLM.
- Never send emails without approval from the IT consultant on the output in the PowerPoint.
- Never log credentials or include them in the PowerPoint or email.

## Scope / boundaries
- Use the following modules:
  - Performance & Goals
  - Platform
  - Recruiting
  - Succession & Development
  - Career and Talent Development
  - Employee Central
  - Learning
  - Onboarding
- In the test phase, use all available historical data on the SAP SuccessFactors release notes site.
- When used in production, always detect the latest release.

## Trigger & frequency
- The agent runs monthly.
- The IT consultant HR reviews the output in the PowerPoint each time, so human oversight is maintained.

## Approval flow
- The agent only publishes the PowerPoint after approval from the IT consultant.
- If the IT consultant rejects the output, the agent must log this in a project log and then re-execute the entire process until the IT consultant gives approval.
- The IT consultant must provide mandatory feedback and explain why the output was rejected.

## Output specification
- In the test phase, generate an own PowerPoint.
- Split parts of the PowerPoint across all modules.
- For each change, include:
  - The reference number
  - The size of the change
  - Whether configuration is required
  - A URL to the specific change on the Release Notes site

## Data & access
- The agent needs credentials for:
  - An S-User ID on the SAP SuccessFactors Release Notes site
  - ShareNet API
  - SAP SuccessFactors OData
  - Microsoft Graph
- The LLM may only use the text of the relevant documents within the document manager for the current configuration, and not documents that do not contain configuration.
- The LLM may not see personal data of employees within Agrifirm.

## Error handling — limits of self-recovery
- The agent may resolve the following on its own:
  - Errors when extracting release notes
  - Errors in PowerPoint generation
  - Errors when generating and sending notification emails
  - Errors when publishing to the ShareNet page
- The agent may not resolve the following on its own and must escalate:
  - Errors when extracting documentation of the current configuration

## Key-users list
- Once the key-users are known, a JSON file will be added to the folder containing email, name and module per key-user.

## Audit trail
- Logging must occur at the following moments:
  - After detection of release notes
  - After retrieving the required documentation from the Release Notes site and the configuration documentation
  - After extracting text from the files
  - After comparing the release notes with the documentation of the configuration
  - After generating the PowerPoint
  - After the IT consultant's review
  - After publishing the PowerPoint to ShareNet
  - After generating a notification email for each key-user
  - After sending the notification email
- Create a file in the project folder where these logs are stored.

## Success criteria
- Errors per run
- Lead time
- % correctly identified impact
