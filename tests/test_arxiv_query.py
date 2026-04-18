import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

from scripts.arxiv_query import parse_feed


SAMPLE_FEED = """<?xml version="1.0" encoding="UTF-8"?>
<feed xmlns="http://www.w3.org/2005/Atom">
  <entry>
    <id>http://arxiv.org/abs/2404.01234v1</id>
    <updated>2024-04-01T00:00:00Z</updated>
    <published>2024-04-01T00:00:00Z</published>
    <title>Structured Testing for Agentic Workflows</title>
    <summary>We study how to make workflow automation more reliable.</summary>
    <author>
      <name>Alice Example</name>
    </author>
    <author>
      <name>Bob Example</name>
    </author>
    <link title="pdf" href="http://arxiv.org/pdf/2404.01234v1" rel="related" type="application/pdf"/>
    <category term="cs.AI"/>
    <category term="cs.LG"/>
  </entry>
</feed>
"""


class ParseFeedTests(unittest.TestCase):
    def test_parse_feed_returns_candidate_records(self) -> None:
        records = parse_feed(SAMPLE_FEED)

        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["arxiv_id"], "2404.01234v1")
        self.assertEqual(records[0]["title"], "Structured Testing for Agentic Workflows")
        self.assertEqual(records[0]["authors"], ["Alice Example", "Bob Example"])
        self.assertEqual(records[0]["categories"], ["cs.AI", "cs.LG"])
        self.assertEqual(records[0]["pdf_url"], "http://arxiv.org/pdf/2404.01234v1")


if __name__ == "__main__":
    unittest.main()
