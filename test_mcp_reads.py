import os
import unittest
from unittest.mock import AsyncMock, MagicMock, patch

from src.clients.twitterapi_client import TwitterAPIClient


@patch.dict(os.environ, {"MCP_X_READ_PROVIDER": "blipbird", "BLIPBIRD_API_KEY": "test",
                         "TWITTER_API": "old"}, clear=True)
class ReadTests(unittest.IsolatedAsyncioTestCase):
    async def test_read_key_and_endpoint(self):
        with patch("src.clients.twitterapi_client.aiohttp.ClientSession") as session:
            get = MagicMock()
            session.return_value.__aenter__.return_value.get = get
            response = get.return_value.__aenter__.return_value
            response.status = 200
            response.json = AsyncMock(return_value={"tweets": [{"id": "1", "text": "post"}]})
            rows = await TwitterAPIClient().get_user_tweets("desk", limit=1)
            self.assertEqual(rows[0]["text"], "post")
            get.assert_called_once()
            self.assertEqual(get.call_args.args[0], "https://api.blipbird.com/twitter/tweet/advanced_search")
            self.assertEqual(get.call_args.kwargs["headers"]["X-API-Key"], "test")
            self.assertEqual(get.call_args.kwargs["params"]["query"], "from:desk")
            self.assertFalse(get.call_args.kwargs["allow_redirects"])
            response.status = 429
            with self.assertRaisesRegex(Exception, "429"):
                await TwitterAPIClient().get_tweet("1")
            self.assertEqual(get.call_count, 2)

    async def test_followers_use_cursor_not_page_size(self):
        client = TwitterAPIClient()
        client._make_request = AsyncMock(side_effect=[
            {"followers": [{"userName": "a", "followers_count": 12}],
             "has_next_page": True, "next_cursor": "opaque"},
            {"followers": [{"userName": "b"}], "has_next_page": True, "next_cursor": "opaque"},
        ])
        rows = await client.get_followers("@desk", limit=50)
        self.assertEqual([row["username"] for row in rows], ["a", "b"])
        self.assertEqual(rows[0]["metrics"]["followers"], 12)
        self.assertEqual(client._make_request.await_count, 2)
        self.assertEqual(client._make_request.await_args.args[1], {"cursor": "opaque", "userName": "desk"})

    async def test_no_legacy_key_reuse(self):
        del os.environ["BLIPBIRD_API_KEY"]
        with self.assertRaisesRegex(ValueError, "BLIPBIRD_API_KEY"):
            TwitterAPIClient()
        self.assertEqual(TwitterAPIClient("explicit").base_url, "https://api.twitterapi.io")
        del os.environ["MCP_X_READ_PROVIDER"]
        self.assertEqual(TwitterAPIClient().api_key, "old")
