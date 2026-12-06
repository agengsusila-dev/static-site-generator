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

    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = TextNode.text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

    def test_bold(self):
        node = TextNode("This is bold", TextType.BOLD)
        html_node = TextNode.text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "This is bold")
        self.assertEqual(html_node.to_html(), "<b>This is bold</b>")

    def test_italic(self):
        node = TextNode("This is italic", TextType.ITALIC)
        html_node = TextNode.text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "i")
        self.assertEqual(html_node.value, "This is italic")
        self.assertEqual(html_node.to_html(), "<i>This is italic</i>")

    def test_code(self):
        node = TextNode("print('hello')", TextType.CODE)
        html_node = TextNode.text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "code")
        self.assertEqual(html_node.value, "print('hello')")
        self.assertEqual(html_node.to_html(), "<code>print('hello')</code>")

    def test_link(self):
        node = TextNode("Klik di sini", TextType.LINK, "https://www.boot.dev")
        html_node = TextNode.text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, "Klik di sini")
        self.assertEqual(html_node.props, {"href": "https://www.boot.dev"})
        self.assertEqual(
            html_node.to_html(),
            '<a href="https://www.boot.dev">Klik di sini</a>',
        )

    def test_image(self):
        node = TextNode("Deskripsi gambar", TextType.IMAGE,
                        "https://example.com/img.png")
        html_node = TextNode.text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")
        self.assertEqual(
            html_node.props,
            {"src": "https://example.com/img.png", "alt": "Deskripsi gambar"},
        )
        self.assertEqual(
            html_node.to_html(),
            '<img src="https://example.com/img.png" alt="Deskripsi gambar"></img>',
        )

    def test_invalid_text_type_raises(self):
        node = TextNode("Teks aneh", "unknown_type")
        with self.assertRaises(Exception):
            TextNode.text_node_to_html_node(node)

    def test_delim_code(self):
        node = TextNode("This is text with a `code block` word", TextType.TEXT)
        new_nodes = TextNode.split_nodes_delimiter([node], "`", TextType.CODE)
        self.assertListEqual(
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" word", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_delim_bold(self):
        node = TextNode("This is text with a **bolded** word", TextType.TEXT)
        new_nodes = TextNode.split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertListEqual(
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("bolded", TextType.BOLD),
                TextNode(" word", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_delim_bold_double(self):
        node = TextNode(
            "This is text with a **bolded** word and **another**", TextType.TEXT
        )
        new_nodes = TextNode.split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertListEqual(
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("bolded", TextType.BOLD),
                TextNode(" word and ", TextType.TEXT),
                TextNode("another", TextType.BOLD),
            ],
            new_nodes,
        )

    def test_delim_italic(self):
        node = TextNode("This is text with an _italic_ word", TextType.TEXT)
        new_nodes = TextNode.split_nodes_delimiter(
            [node], "_", TextType.ITALIC)
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(" word", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_delim_bold_and_italic(self):
        node = TextNode("**bold** and _italic_", TextType.TEXT)
        new_nodes = TextNode.split_nodes_delimiter([node], "**", TextType.BOLD)
        new_nodes = TextNode.split_nodes_delimiter(
            new_nodes, "_", TextType.ITALIC)
        self.assertListEqual(
            [
                TextNode("bold", TextType.BOLD),
                TextNode(" and ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
            ],
            new_nodes,
        )

    def test_non_text_node_untouched(self):
        nodes = [
            TextNode("Sudah bold", TextType.BOLD),
            TextNode("Teks dengan `kode`", TextType.TEXT),
        ]
        new_nodes = TextNode.split_nodes_delimiter(nodes, "`", TextType.CODE)
        self.assertListEqual(
            [
                TextNode("Sudah bold", TextType.BOLD),
                TextNode("Teks dengan ", TextType.TEXT),
                TextNode("kode", TextType.CODE),
            ],
            new_nodes,
        )

    def test_unclosed_delimiter_raises(self):
        node = TextNode("Teks dengan **bold yang tidak ditutup", TextType.TEXT)
        with self.assertRaises(ValueError):
            TextNode.split_nodes_delimiter([node], "**", TextType.BOLD)


if __name__ == "__main__":
    unittest.main()
