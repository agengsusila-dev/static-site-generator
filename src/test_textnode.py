import unittest
from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_not_eq(self):
        node = TextNode("This is a text node", TextType.CODE)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertNotEqual(node, node2)

    def test_image(self):
        nodeImage = TextNode("Bootdev Logo", TextType.IMAGE,
                             "https://www.boot.dev/img/bootdev-logo-full-240.webp")
        imageUrl = "https://www.boot.dev/img/bootdev-logo-full-240.webp"
        self.assertEqual(nodeImage.url, imageUrl)

    def test_none_url(self):
        brokenLink = TextNode("Broken Link", TextType.LINK)
        self.assertEqual(brokenLink.url, None)
        self.assertEqual(brokenLink.text_type.value, "link")


if __name__ == "__main__":
    unittest.main()
