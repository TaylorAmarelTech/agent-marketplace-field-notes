# Twelve questions for an agent marketplace buyer

Reviewed December 20, 2026 UTC. These observations come from public documentation and a reanalysis of published measurements. Eleven questions have answers within that scope. The installation-preview question requires an observed installation.

## Cost and quality

### 1. Does a Claude Code plugin estimate cover its MCP tools?

The projected token report excludes MCP tool schemas because they resolve at runtime. A server can appear in the inventory while its schema cost is absent. Inspect the MCP category in `/context` with the plugin enabled. To estimate its marginal contribution, compare equivalent sessions with and without it. [Claude Code measurement guide](https://code.claude.com/docs/en/plugins/measure)

### 2. What should a Baltor harness pilot count?

Hold the model revision and workload fixed. Track model usage, active work time, memory, plan allowances, top-ups, retries, migration and reviewer time. For customer-supplied keys, the provider bills model calls. Include applicable platform routing fees separately. HarnessRouter’s pricing page gave conflicting statements about tracing charges at review time, so confirm that line item before quoting a total. [Cloud pricing](https://harnessrouter.ai/pricing) · [Care Prep methodology](https://harnessrouter.ai/benchmarks)

### 3. Which same-model comparisons support a price per qualifying result?

None of the four pairs had a strict grounding pass on both sides. The largest ratio included a configuration with no completed attempts. The GPT-5.2 pair illustrates the opposite problem. Both configurations finished every attempt, and neither passed strict grounding. [Recalculation, scope and attribution](README.md#when-the-cheaper-harness-completes-zero-runs) · [HarnessRouter data](https://harnessrouter.ai/benchmarks)

## Approval and purchase

### 4. Does resubmitting a Microsoft Agent Builder agent add a second pending review?

Microsoft permits a single pending submission per agent. Resubmitting replaces it. Shared users can see an update while the store still serves the last approved version. Count pending submissions by agent independently of the versions users can see. [Microsoft submission guide](https://learn.microsoft.com/en-us/plugins/agent-builder-submit-to-org-catalog)

### 5. Can a Gemini Enterprise Marketplace request arrive after purchase?

Yes. A purchased agent can still await integration. The request count tracks people asking for the agent. It cannot establish the number of new buyers. Retain the Marketplace product ID as well as the gallery section because a third-party product can later appear under “From your organization.” [Google request workflow](https://docs.cloud.google.com/gemini/enterprise/docs/register-and-manage-marketplace-agents) · [Agent gallery](https://docs.cloud.google.com/gemini/enterprise/docs/agent-gallery)

### 6. Can the person notified about an agent order it?

A notification establishes who received the request. Purchasing authority depends on the grants at the relevant resource. Both Gemini Enterprise Admin and Consumer Procurement Entitlement Viewer include entitlement inspection and omit `consumerprocurement.orders.place`. Consumer Procurement Administrator includes both capabilities, and one person can hold multiple roles. [IAM permission index](https://docs.cloud.google.com/iam/docs/roles-permissions/consumerprocurement) · [Purchasing permissions](https://docs.cloud.google.com/marketplace/docs/access-control)

## Execution and credentials

### 7. Who approves an OpenClaw command in Discord?

When native approvals are active, the decision buttons are restricted to resolved approvers. The initiating user can also be an approver if authorized. Pairing alone cannot establish who has decision authority. [Discord access](https://docs.openclaw.ai/channels/discord/access-control) · [Pairing](https://docs.openclaw.ai/channels/pairing) · [Approval rules](https://docs.openclaw.ai/tools/exec-approvals)

### 8. Do Telegram and Discord send the same approval prompt by default?

For an otherwise eligible channel with a resolved approver, an omitted `execApprovals.enabled` enables Telegram’s automatic native delivery. Discord requires explicit enablement for that route. Both default to direct messages when active. Sending the prompt to a shared channel can expose command text to readers who cannot approve it. Record audience separately from authority. [Telegram](https://docs.openclaw.ai/channels/telegram/rich-messages.md) · [Discord](https://docs.openclaw.ai/channels/discord/rich-messages.md)

### 9. Do both Z.ai Cline recipes keep credentials out of the URL?

The primary StreamableHttp example puts the placeholder in an authorization header. The older SSE fallback places it in a URL query parameter. Review both locations when redacting diagnostics. The example shows where a value would go. Actual exposure or logging was unobserved. [Z.ai web-search setup](https://docs.z.ai/devpack/mcp/search-mcp-server)

## Downloads and installation

### 10. What does a Baltor buyer keep after cancellation?

Cancellation stops the next payment. Files already saved locally remain on the computer, and each item’s licence governs its use. Fetching the same version again triggers an access and identity check. Some Public Good items remain available with a free account. A once-per-version usage record cannot settle future access. [Pricing](https://baltor.ai/pricing) · [Usage](https://baltor.ai/docs/usage) · [Terms](https://baltor.ai/terms) · [Access checks](https://baltor.ai/security)

### 11. Did Smithery’s listing disclose every change on installation?

**Unknown.** Smithery retired its connection service on October 31, 2026. Its Notion listing points to a direct vendor endpoint and carries an October 15 tool check date. Answering the installation question would require the same host version, a saved preview, a defined observation window and a record of the changes actually made. [Smithery transition](https://www.smithery.ai/future) · [Notion entry](https://www.smithery.ai/servers/notion)

### 12. Can a user reconstruct a Notion Skill with a 6 MiB supporting file?

The MCP skill download tool returns instructions, a version, directory paths and file references. It is unavailable in eval mode and workspace-owned MCP connections. A 6 MiB attachment exceeds the separate file reader’s 5 MiB limit. Eligible users can use the download link or obtain the whole directory through the Agent Skills API. A private link still requires sign-in. The archive URL is temporary. Verify local file contents separately from the content version. [Notion Skills via MCP](https://developers.notion.com/guides/mcp/notion-skills) · [Directory archive](https://developers.notion.com/reference/agent-skills/get-skill-directory)

[Source register](sources.json) · [Reproduce the cost comparison](README.md#reproduce-the-comparison)
