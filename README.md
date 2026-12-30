<!-- mcp-name: com.subtextapi/youtube-transcript -->

# Subtext: remote MCP server for YouTube, TikTok, Instagram and X transcripts + 5 Agent Skills

**Let your AI agent read what is said in public YouTube, TikTok, Instagram and X videos, plus YouTube comments with replies. Connect one hosted MCP URL (Streamable HTTP, OAuth 2.1) or install 5 Agent Skills for YouTube.**

[![Install in Cursor](https://img.shields.io/badge/Cursor-Install_MCP-000000?style=for-the-badge&logo=cursor&logoColor=white)](https://cursor.com/en/install-mcp?name=subtext&config=eyJ1cmwiOiJodHRwczovL3N1YnRleHRhcGkuY29tL21jcCJ9)
[![Install in VS Code](https://img.shields.io/badge/VS_Code-Install_MCP-0098FF?style=for-the-badge&logo=visualstudiocode&logoColor=white)](https://insiders.vscode.dev/redirect?url=vscode%3Amcp%2Finstall%3F%7B%22name%22%3A%22subtext%22%2C%22url%22%3A%22https%3A%2F%2Fsubtextapi.com%2Fmcp%22%7D)
[![OpenClaw Guide](https://img.shields.io/badge/OpenClaw-5_Skills_Pack-222222?style=for-the-badge)](https://subtextapi.com/openclaw-youtube-transcript-skill)
[![Website](https://img.shields.io/badge/Web_Tool-Free_No_Sign--Up-111111?style=for-the-badge)](https://subtextapi.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-4CAF50?style=for-the-badge)](LICENSE)

[![Subtext MCP connector](https://glama.ai/mcp/connectors/com.subtextapi/youtube-transcript/badges/score.svg)](https://glama.ai/mcp/connectors/com.subtextapi/youtube-transcript)
[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-vsaranyuk-youtube-transcript-mcp-51c9fea3/badge.svg)](https://www.tensorblock.co/mcp/servers/github-vsaranyuk-youtube-transcript-mcp-51c9fea3)


---

## Why

Without a transcript and comments tool, every AI assistant hits the same wall:

```text
You:   Summarize the key claims in https://www.youtube.com/watch?v=arj7oStGLkU
       and tell me what viewers disagreed with in the comments.
Agent: I can't watch YouTube videos or read comments directly.
```

With **Subtext** connected over remote MCP or the 5-skill pack:

```text
You:   Fact-check this video and mine the top comments for objections.
Agent: -> get_transcript(video="arj7oStGLkU", format="text", timestamps=true)
       -> get_comments(video="arj7oStGLkU", sort="top", limit=100, format="md")
       Returns a timestamped claim audit + ranked viewer objections with verbatim quotes & likes.
```

### How Subtext compares

| | Subtext Remote MCP + 5 Skills | Local `yt-dlp` / scraper MCP | YouTube Data API |
| --- | --- | --- | --- |
| **Security & supply chain** | Hosted HTTP MCP (0 local code execution) or inspectable `bash` + `curl` scripts (no `jq`/npm/pip) | Runs third-party local packages (`npx`/`uvx`/`ffmpeg`) on your machine | Google Cloud project + OAuth app |
| **Cloud / VPS IPs** | Works reliably from AWS, Vercel, Hetzner, Docker | Frequently hits `RequestBlocked` / `IpBlocked` / bot checks | Does not serve third-party captions |
| **Context-window hygiene** | 13 MCP tools + `start`/`end` time slicing + `max_chars` cap | Bloated schemas or broken long-video pagination | N/A |
| **Viewer comments & replies** | Built-in (`get_comments` + `youtube-comment-mining` skill) | Rarely included | Strict quota limits |
| **Auto-dubbed videos** | Picks original audio track by default | Often returns wrong auto-dubbed track | N/A |
| **Zero-friction test** | Anonymous daily trial + 50 free credits on browser sign-up (no card) + x402 USDC | Local install required | Quota setup required |

---

## Quick Start — 5 Agent Skills (`skills.sh`, OpenClaw, Claude Code, Codex, Cursor)

Install the full 5-skill pack (works over remote MCP when connected, or falls back automatically to zero-dependency `bash` + `curl` scripts with anonymous daily trial and headless 6-digit email sign-up):

```bash
npx skills add vsaranyuk/youtube-transcript-mcp --all
```

Or paste one sentence into **OpenClaw**:

```text
Install the Subtext YouTube skill pack from https://github.com/vsaranyuk/youtube-transcript-mcp and use youtube-transcript, youtube-comment-mining, youtube-video-to-notes, youtube-repurpose, and youtube-fact-check.
```

### What's in the 5-skill pack

| Skill | Job it does (JTBD) | Credits | Path |
| --- | --- | --- | --- |
| **`youtube-transcript`** | Base transport: raw captions (`text`, `md`, `srt`, `vtt`, `json`), free language pre-check, long-video slicing, 24h free `Idempotency-Key` retries, and zero-dependency `scripts/*.sh` helpers. | 1 (`languages` free) | [`skills/youtube-transcript/SKILL.md`](skills/youtube-transcript/SKILL.md) |
| **`youtube-comment-mining`** | Voice-of-customer (VoC) mining over top comments and replies: pain points, buyer objections, switching triggers, feature requests, and verbatim copy bank with likes. | 1 (2 w/ replies) | [`skills/youtube-comment-mining/SKILL.md`](skills/youtube-comment-mining/SKILL.md) |
| **`youtube-video-to-notes`** | Distills 1-3 hour podcasts, lectures, and talks into Obsidian/Markdown study notes with YAML frontmatter, mental models, verbatim quotes, and clickable `?t=` timestamps. | 1 (context-capped) | [`skills/youtube-video-to-notes/SKILL.md`](skills/youtube-video-to-notes/SKILL.md) |
| **`youtube-repurpose`** | Turns one YouTube video into X threads, LinkedIn posts, newsletter drafts, SEO blog outlines, and 30-60s Shorts cut-lists grounded in exact quotes (plus optional comment hooks). | 1 (+1 optional) | [`skills/youtube-repurpose/SKILL.md`](skills/youtube-repurpose/SKILL.md) |
| **`youtube-fact-check`** | Audits factual claims, stats, and benchmarks by cross-checking timestamped captions, viewer comment corrections, and live web sources. | 2 (transcript + comments) | [`skills/youtube-fact-check/SKILL.md`](skills/youtube-fact-check/SKILL.md) |

Bundled shell helpers (pure `bash` + `curl`, zero `jq`/Python/Node): [`transcript.sh`](skills/youtube-transcript/scripts/transcript.sh) · [`comments.sh`](skills/youtube-transcript/scripts/comments.sh) · [`languages.sh`](skills/youtube-transcript/scripts/languages.sh) · [`account.sh`](skills/youtube-transcript/scripts/account.sh) · [`auth-setup.md`](skills/youtube-transcript/references/auth-setup.md)

<details>
<summary><strong>Install a single skill, Hermes Agent, or manual copy</strong></summary>

```bash
# Single skill only (each skill includes a self-contained curl fallback)
npx skills add vsaranyuk/youtube-transcript-mcp --skill youtube-comment-mining

# Hermes Agent
hermes skills install skills-sh/vsaranyuk/youtube-transcript-mcp/skills/youtube-transcript

# Manual copy into Claude Code / OpenClaw
git clone https://github.com/vsaranyuk/youtube-transcript-mcp.git
cp -r youtube-transcript-mcp/skills/* ~/.claude/skills/
```

</details>

---

## Quick Start — Remote MCP (OAuth 2.1, no API key needed)

Remote Streamable HTTP endpoint:

```text
https://subtextapi.com/mcp
```

- **Claude.ai / Claude Desktop / Mobile & ChatGPT:** add `https://subtextapi.com/mcp` under **Settings → Connectors** and sign in via OAuth 2.1 (50 free credits on browser sign-up, no credit card).
- **Cursor:** click **[Install in Cursor](https://cursor.com/en/install-mcp?name=subtext&config=eyJ1cmwiOiJodHRwczovL3N1YnRleHRhcGkuY29tL21jcCJ9)** above, or paste the URL into MCP settings.
- **Claude Code (OAuth):**
  ```bash
  claude mcp add --transport http subtext https://subtextapi.com/mcp
  # Then run /mcp in Claude Code and choose Authenticate
  ```
- **OpenAI Codex CLI (OAuth):**
  ```bash
  codex mcp add subtext --url https://subtextapi.com/mcp
  codex mcp login subtext
  ```

<details>
<summary><strong>Connect with a static Bearer API key instead</strong></summary>

Create a free API key at [subtextapi.com/account](https://subtextapi.com/account) (50 free credits on browser sign-up) and export `SUBTEXT_API_KEY`.

```bash
claude mcp add --transport http subtext https://subtextapi.com/mcp \
  --header "Authorization: Bearer $SUBTEXT_API_KEY"
```

- Claude Code config: [`mcp/claude-code.mcp.json`](mcp/claude-code.mcp.json)
- Cursor config: [`mcp/cursor.mcp.json`](mcp/cursor.mcp.json)

</details>

---

## Available MCP Tools & Built-in MCP Prompts

### 13 MCP Tools

| Tool | Cost | Description |
| --- | --- | --- |
| `get_transcript` | 1 credit | Fetch captions for any public YouTube URL or 11-char video ID in `text`, `md`, `srt`, `vtt`, or `json` (with `lang`, `translate`, `timestamps`, `start`, `end`, `max_chars`). Failed calls cost 0 credits. |
| `get_comments` | 1 credit / page | Fetch public viewer comments and reply threads as `md`, `json`, `csv`, or `text` (`top`/`newest`, cursor pagination, `search`, `max_chars`; 2 credits with `include_replies=true`, 0 on disabled/errors). |
| `list_languages` | Free | List available caption tracks, translation targets, and video metadata (`title`, `author`, `default_language`) as JSON. |
| `get_account` | Free | Check the credit balance, plan and rate limit, plus the spending limit of a capped API key. |
| `get_social_transcript` | from 2 universal credits | Transcribe a public TikTok, Instagram or X video, or translate its speech to English. Captions cost 2 credits; AI transcription costs 2 plus 1 for each started minute. Set `max_credits` to cap a call. |
| `get_video_metadata` | 1 credit | Title, description, channel, duration, views, tags, chapters and caption tracks of a YouTube video. |
| `search_youtube` | 1 credit / page | Search YouTube videos, channels or playlists. |
| `get_playlist_videos` | 1 credit / page | List the videos of a playlist. |
| `list_channel_videos` | 1 credit / page | List a channel's videos, Shorts or streams. |
| `get_channel_latest` | Free | About 15 latest uploads of a channel. |
| `resolve_channel` | Free | Turn an @handle or URL into a channel ID. |
| `batch_transcripts` | 1 credit / transcript | Start a job for up to 50 YouTube videos, a playlist or a channel. |
| `get_job_status` | Free | Read the progress and results of a batch job. |

TikTok, Instagram and X need universal credits, which the YouTube-only Starter plan does not include. See [pricing](https://subtextapi.com/pricing).

### 4 Built-in MCP Prompts (Slash Commands)

Even without installing skills locally, connected MCP clients receive 4 built-in prompts (0 credits to list or open):
- `comment_mining(video, goal, include_replies)` — VoC research over viewer comments and replies
- `video_to_notes(video, style)` — Obsidian / study / executive notes with clickable `?t=` timestamps
- `repurpose_video(video, format, with_comments)` — X threads, LinkedIn posts, newsletters, Shorts cut-lists
- `fact_check_video(video)` — claim audit combining transcript, viewer corrections, and live web search

---

## Links & Machine-Readable Docs

- **Guides:** [Social media MCP server](https://subtextapi.com/social-media-mcp-server) · [OpenClaw 5-Skill Pack](https://subtextapi.com/openclaw-youtube-transcript-skill) · [YouTube MCP Server](https://subtextapi.com/youtube-mcp-server) · [Claude Code Guide](https://subtextapi.com/youtube-transcript-claude-code)
- **Free Web Tools (no sign-up):** [Transcript Generator](https://subtextapi.com) · [Comments Exporter](https://subtextapi.com/youtube-comments-exporter) · [Comment Finder](https://subtextapi.com/youtube-comment-finder)
- **API & MCP Reference:** [subtextapi.com/api](https://subtextapi.com/api) · [Markdown (`/api.md`)](https://subtextapi.com/api.md) · [OpenAPI 3.1](https://subtextapi.com/api/openapi.json)
- **Agent Discovery:** [`/llms.txt`](https://subtextapi.com/llms.txt) · [`/.well-known/agent-skills/index.json`](https://subtextapi.com/.well-known/agent-skills/index.json) · [`/.well-known/x402`](https://subtextapi.com/.well-known/x402)
- **Official MCP Registry:** `com.subtextapi/youtube-transcript` ([`server.json`](server.json))
- **Glama Connector:** [glama.ai/mcp/connectors/com.subtextapi/youtube-transcript](https://glama.ai/mcp/connectors/com.subtextapi/youtube-transcript)

## License

[MIT](LICENSE)
