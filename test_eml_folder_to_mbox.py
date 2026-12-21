import io
import unittest

from eml_folder_to_mbox import split_headers_body, write_mbox_message


class HeaderBoundaryTests(unittest.TestCase):
    def test_forwarded_message_keeps_body_and_outer_labels(self):
        raw = (b"Subject: forward\nStatus: R\n\n"
               b"From original sender\r\nStatus: forwarded\r\n\r\nText\r\n")
        out = io.BytesIO()
        write_mbox_message(out, raw, "Inbox", 0)
        message = out.getvalue().split(b"\n", 1)[1]
        self.assertEqual(
            message,
            b"Subject: forward\nStatus: O\nX-Keywords: Inbox\n\n"
            b">From original sender\r\nStatus: forwarded\r\n\r\nText\r\n\n",
        )

    def test_separator_uses_header_line_ending(self):
        for nl in (b"\n", b"\r\n"):
            for blank in (b"\n", b"\r\n"):
                with self.subTest(nl=nl, blank=blank):
                    raw = b"Subject: test" + nl + blank + b"body"
                    self.assertEqual(split_headers_body(raw), (b"Subject: test", nl, b"body"))
