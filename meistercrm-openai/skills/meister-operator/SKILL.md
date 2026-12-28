---
name: meister-operator
description: Use the connected MeisterCRM MCP to browse the interactive catalog, find items and rates, and manage workspace settings, leads, tasks, correspondence, catalog records, proposals and itineraries. Create Included & Excluded sets and apply them to Drafts. Build a sample itinerary or proposal from a website and verify its services and demo quote.
---

# Meister Operator

Read [Approval gates](references/approval-gates.md) first for the actions that require user confirmation. Then open the reference for the requested area. Use the tools available on the current connection.

## Workspace and customers

| Reference | What it covers |
| --- | --- |
| [Workspace and settings](references/workspace-and-settings.md) | Workspace defaults, proposal sets, profile, members, seats, Brand Kit and external agency contacts and logos in Agency References. |
| [Integrations](references/integrations.md) | Connect a client, select MCP permissions and check workspace access. |
| [Pipeline](references/pipeline.md) | Find leads by stage and move a lead through the pipeline. |
| [Leads](references/lead.md) | Find, create, update, tag, assign and delete leads. Match agency representatives, handle shared email domains and build traveler rosters using ages at arrival or party counts. |
| [Tasks](references/tasks.md) | Find, create, assign, edit, resolve and reopen lead tasks. |
| [Email](references/email.md) | Select a mailbox, read a thread, reply or send an email. |
| [Chat and WhatsApp](references/whatsapp.md) | Find a chat, read messages, reply or send to a number. |
| [Message templates](references/communications/templates.md) | Manage multilingual email and WhatsApp templates, render them and fill missing values. |

## Proposals and onboarding

| Reference | What it covers |
| --- | --- |
| [Proposal menu](references/proposal.md) | Create blank or template-based Drafts, verify branding, price visibility and included services, and save reusable templates. |
| [Themes and presentation](references/themes.md) | Create or reuse Included & Excluded sets in Settings, apply them to Drafts, and configure themes, headers, detail cards and footers. |
| [Itinerary and quotation](references/itinerary.md) | Choose destination cards, group multiday reservations and verify booking IDs, transport routes and totals. Find editor pricing actions. |
| [Website itinerary and customer onboarding](references/website-itinerary.md) | Build a service-by-service sample from a website or brochure. Use supplied photos and verify destination cards, routes, stays and departure. |

## Destinations and catalog

Use `open_catalog` only when the user asks to browse interactively, open a catalog search panel or inspect a contract drawer. Use `list_catalog_items` for ordinary searches, counts, itinerary planning, automation and verification, or when interactive browsing is unavailable. For factual rate questions use `list_catalog_contracts` on the matched parent.

| Reference | What it covers |
| --- | --- |
| [Destination setup](references/destination-setup.md) | Resolve geographic stops and transit endpoints, initialize destination details and verify text and photos. |
| [Catalog item types](references/catalog/item-types.md) | Identify the catalog type, parent and writable fields for each service. |
| [Catalog records](references/catalog/master-records.md) | Choose interactive browsing or a data lookup, maintain descriptions and pictures, verify galleries and remove or replace individual slides. |
| [File uploads](references/catalog/file-uploads.md) | Send an original photo, agency logo, PDF or workbook directly from local storage and verify the receipt. |
| [Catalog contracts](references/catalog/contracts.md) | Inspect and maintain individual supplier rates and their coverage. |
| [Catalog imports and exports](references/catalog/import-export.md) | Stage and validate a workbook, import reviewed rates, attach a contract PDF or export catalog data. |
| [Demo itinerary items](references/catalog/demo-itinerary-items.md) | Prepare demo destinations and transport, verify lodging galleries, set illustrative room rates and record missing supplier terms. |

## Areas awaiting MCP tools

These empty references reserve a home for future tools. Use the corresponding CRM screen for these areas today.

| Reference | Responsibility |
| --- | --- |
| [Dashboard](references/dashboard.md) | Dashboard reports and performance metrics. |
| [Bookings](references/bookings.md) | Booking management, supplier confirmations and vouchers. |
| [News](references/news.md) | Workspace news and announcements. |
| [Workflow editor](references/workflow-editor.md) | Authoring workflow definitions. |
| [Automations](references/automations.md) | Configuring triggers and scheduling workflows. |
| [Web forms](references/web-forms.md) | Creating and managing enquiry forms and widgets. |
| [Custom proposal domains](references/custom-domains.md) | Configuring and verifying a workspace's proposal domain. |
| [Payments](references/payments.md) | Managing workspace payment accounts and payment integrations. |
| [Permissions](references/permissions.md) | Defining role permissions. Member role assignments are covered in Workspace and settings. |
| [General settings](references/general-settings.md) | Onboarding status and age and rating thresholds. |

**Maintaining this index.** Link every file under `references/` here with a one-line description of its responsibility, including empty placeholders. Update the entry whenever you add, rename, move or change a reference. Keep tool lists and procedures in the owning reference.
