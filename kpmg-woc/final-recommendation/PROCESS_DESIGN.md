# WOC current and proposed process

Current-state map below is derived from the fictional case narrative, not a measured workflow study.

```mermaid
flowchart TD
 A[Customer inquiry] --> B{Contact channel}
 B --> C[Separate email or social inbox]
 B --> D[Phone or web intake]
 C --> E[Staff search scattered information]
 D --> E
 E --> F[Reply or request more details]
 F --> G[Customer follows up]
 G --> E
 F --> H[Manager compiles partial reports]
```

The missing shared owner and common knowledge source are case-based design problems. The channel averages identify where to investigate first, without proving the process caused every delay.

```mermaid
flowchart TD
 A[All support channels] --> B[Shared CRM ticket and owner]
 B --> C{Verified routine answer}
 C -->|Yes| D[FAQ or staff-reviewed draft]
 C -->|No or high risk| E[Trained staff review]
 D --> F[Staff confirmation and response]
 E --> F
 F --> G[Resolution record and dashboard]
 G --> H[FAQ and workflow review]
 H --> B
```

The design changes intake and ownership, reuses a maintained knowledge base, and adds manager visibility. Live stock and transactions require separate authenticated system integration. The browser demonstration does not implement that integration.
