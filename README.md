# MCP X Server

Minimalist X (Twitter) MCP server with 32 tools for Claude Code.

## Quick Install (3 Steps)

```bash
# 1. Clone and setup
git clone https://github.com/bigsky77/mcp-x-server.git
cd mcp-x-server
./scripts/setup.sh

# 2. Add your cookies (export from browser while logged into twitter.com)
# Save to config/cookies.json

# 3. Add to Claude Code
claude mcp add mcp-x-server "$(pwd)/venv/bin/python" -m src.server
```

Test it works:
```bash
claude mcp call mcp-x-server search_tweets '{"query":"AI", "limit":1}'
```

## X read tools

[TwitterAPI.io](https://twitterapi.io/) shut down on 2026-12-19. To opt in, set `MCP_X_READ_PROVIDER=blipbird` and `BLIPBIRD_API_KEY` in the MCP server environment, then restart. The old `TWITTER_API` key is never used for Blipbird. Remove both new variables to revert. Cookie-based actions and unsupported tools are unchanged.

Search, mentions, handle timelines, individual posts, profiles and followers use paid reads. Use a handle for follower lookup. Search and follower pages can contain more records than the local output limit. Billing applies to results returned by the API.

## What You Get

**32 MCP Tools** organized by category:

### Basic Operations (10 tools)
- Search tweets, get user profiles, timelines, mentions
- Post tweets, reply, like, retweet, delete

### Engagement & Context (5 tools)
- Quote tweets with commentary
- Get full conversation threads
- See who retweeted

### Relationships (4 tools)
- Follow/unfollow users
- Get followers and following lists

### Moderation (6 tools)
- Unlike tweets, remove retweets
- Mute/unmute, block/unblock users

### Lists (3 tools)
- Create and manage Twitter lists
- Add/remove users from lists

### Discovery (3 tools)
- Search users
- Bookmark tweets
- Check rate limits

**See [docs/API_REFERENCE.md](docs/API_REFERENCE.md) for complete tool parameters.**

## Usage

Just ask Claude in natural language:

```
"Search for tweets about AI"
"Get the latest tweets from @sama"
"Post a tweet: Hello from MCP X Server!"
"Quote tweet 1234567890 with: Great insights!"
"Get the full conversation thread for tweet 1234567890"
"Follow @elonmusk and add them to my AI Leaders list"
"Create a private list called AI Researchers"
"Check my rate limits"
```

## Architecture

**Simple three-file design:**
- `twikit_client.py` - Write operations (posting, liking, etc.)
- `twscrape_client.py` - Read operations (searching, fetching)
- `server.py` - MCP server with 32 tools

**Authentication:** Cookie-based (export from browser)
**Rate Limits:** ~300 reads/15min, ~50 writes/24h

## Status

✅ **All 32 tools fully functional** (100% success rate)

## Troubleshooting

**Server not starting?**
```bash
# Check Python version (need 3.10+)
python3 --version

# Manually test
cd mcp-x-server
source venv/bin/activate
python -m src.server
# Press Ctrl+C to stop
```

**Cookie issues?**
```bash
# Validate cookies file
cat config/cookies.json | python -m json.tool
```

**Install from another directory?**
```bash
# From your project directory
git clone https://github.com/bigsky77/mcp-x-server.git
cd mcp-x-server
./scripts/setup.sh
# Add cookies to config/cookies.json
claude mcp add mcp-x-server "$(pwd)/venv/bin/python" -m src.server
```

## Requirements

- Python 3.10+
- X (Twitter) account cookies
- Claude Code installed

## Project Structure

```
mcp-x-server/
├── config/
│   ├── config.yaml         # Server configuration
│   └── cookies.json        # Auth cookies (you provide)
├── src/
│   ├── server.py           # MCP server (32 tools)
│   ├── auth/               # Cookie authentication
│   ├── clients/            # TwiKit + Twscrape clients
│   └── utils/              # Rate limiting
├── scripts/
│   ├── setup.sh            # Install dependencies
│   └── verify.sh           # Test installation
└── docs/
    └── API_REFERENCE.md    # Complete tool documentation
```

## Documentation

- **[API_REFERENCE.md](docs/API_REFERENCE.md)** - Complete tool list with parameters
- **[GitHub Issues](https://github.com/bigsky77/mcp-x-server/issues)** - Report bugs

## Contributing

Contributions welcome! Focus areas:
- Add more engagement tools
- Improve error handling
- Add media upload support

## License

MIT License - See LICENSE file for details

---

**Built with:** TwiKit, Twscrape, MCP SDK
**Compatible with:** Claude Code (Anthropic)
