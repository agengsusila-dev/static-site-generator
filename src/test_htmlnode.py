import unittest
from htmlnode import HTMLNode, LeafNode


class TestHTMLNode(unittest.TestCase):
    def test_props_to_html(self):
        node = HTMLNode(
            "a",
            "Klik di sini",
            None,
            {"href": "https://www.google.com", "target": "_blank"},
        )
        self.assertEqual(
            node.props_to_html(),
            ' href="https://www.google.com" target="_blank"',
        )

    def test_props_to_html_none(self):
        node = HTMLNode("p", "Halo dunia")
        self.assertEqual(node.props_to_html(), "")

    def test_values_and_defaults(self):
        node = HTMLNode("div", "Konten")
        self.assertEqual(node.tag, "div")
        self.assertEqual(node.value, "Konten")
        self.assertIsNone(node.children)
        self.assertIsNone(node.props)

    def test_repr(self):
        node = HTMLNode("p", "Paragraf", None, {"class": "text-bold"})
        self.assertEqual(
            repr(node),
            "HTMLNode(p, Paragraf, None, {'class': 'text-bold'})",
        )

    def test_to_html_raises(self):
        node = HTMLNode("p", "Test")
        with self.assertRaises(NotImplementedError):
            node.to_html()

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_a(self):
        node = LeafNode("a", "Klik di sini", {
                        "href": "https://www.google.com"})
        self.assertEqual(
            node.to_html(),
            '<a href="https://www.google.com">Klik di sini</a>',
        )

    def test_leaf_to_html_no_tag(self):
        node = LeafNode(None, "Teks polos tanpa tag")
        self.assertEqual(node.to_html(), "Teks polos tanpa tag")

    def test_leaf_to_html_no_value_raises(self):
        node = LeafNode("p", None)
        with self.assertRaises(ValueError):
            node.to_html()

    def test_leaf_repr(self):
        node = LeafNode("span", "Halo", {"class": "badge"})
        self.assertEqual(
            repr(node),
            "LeafNode(span, Halo, {'class': 'badge'})",
        )


if __name__ == "__main__":
    unittest.main()
