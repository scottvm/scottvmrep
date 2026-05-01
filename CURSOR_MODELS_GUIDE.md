# How to Import / Add More Models in Cursor

Cursor does **not** support importing arbitrary model weights. Instead, you unlock additional models by configuring **API keys** (Bring Your Own Key) or using **OpenAI-compatible endpoints**.

## Primary Method: Add API Keys (Recommended)

1. Press `Cmd/Ctrl + ,` to open **Cursor Settings**.
2. Go to the **Models** tab.
3. Find your provider:
   - **OpenAI** → unlocks GPT-5 series, Codex variants, etc.
   - **Anthropic** → unlocks all Claude 4/4.5/4.6/4.7 models.
   - **Google** → unlocks Gemini models.
   - **Azure OpenAI** or **AWS Bedrock** for enterprise/self-hosted deployments.
4. Paste your API key (or access/secret keys).
5. Click **Verify** → **Save**.

The provider's models will now appear in the **model picker** (top of any chat/Composer/Agent panel). You can also cycle models with `Cmd/Ctrl + /`.

**Important notes**:
- BYOK only affects chat, Composer, and Agents. Tab completions still use Cursor's built-in models.
- Billing goes directly to your provider account.
- Your keys are **not stored** on Cursor servers (routed per-request and discarded).

See official docs: [Bring your own API key](https://cursor.com/docs/settings/api-keys)

## Custom / OpenAI-Compatible Models (e.g. DeepSeek, Ollama, vLLM, Groq, Together.ai, LM Studio)

Cursor supports **any OpenAI-compatible API**:

1. In **Settings > Models**, look for the **"OpenAI Compatible"** or custom endpoint section.
2. Provide:
   - Base URL (e.g. `http://localhost:11434/v1` for Ollama, or your remote endpoint)
   - API key (if required)
   - Model name(s)
3. The custom models will appear in the model picker.

This is the main way to "import" additional models like DeepSeek-V3, local LLMs, or other providers.

## Switching Models & Other Tips

- Click the model name at the top of the chat panel.
- Use **Auto** (cost-efficient) or **Premium** (most capable).
- Many powerful models are hidden by default — select them once to make them visible.
- For subagents (including this Cloud Agent), you can override the model in `.cursor/agents/*.yaml` with a `model:` field.
- Full list of supported models, context windows, Max Mode support, and pricing: [Models & Pricing](https://cursor.com/docs/models-and-pricing.md)

## Useful Links

- [Available Models](https://cursor.com/help/models-and-usage/available-models)
- [Models Reference](https://cursor.com/docs/models-and-pricing.md)
- [Community Forum - Custom Models](https://forum.cursor.com)

**Pro tip**: Check your [Cursor Dashboard](https://cursor.com/dashboard/usage) to see exactly which model was used and your spend.

This guide was generated on 2026-05-01 based on the latest Cursor documentation.
