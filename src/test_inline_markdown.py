import unittest
from textnode import TextNode, TextType
from inline_markdown import split_nodes_image, split_nodes_link, extract_markdown_images, extract_markdown_links, split_nodes_delimiter, text_to_textnodes


class TestInlineMarkdown(unittest.TestCase):
    def test_delim_code(self):
        node = TextNode("This is text with a `code block` word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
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
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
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
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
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
        new_nodes = split_nodes_delimiter(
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
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        new_nodes = split_nodes_delimiter(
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
        new_nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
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
            split_nodes_delimiter([node], "**", TextType.BOLD)

    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual(
            [("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_extract_markdown_images_multiple(self):
        text = (
            "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif) "
            "and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
        )
        matches = extract_markdown_images(text)
        self.assertListEqual(
            [
                ("rick roll", "https://i.imgur.com/aKaOqIh.gif"),
                ("obi wan", "https://i.imgur.com/fJRm4Vk.jpeg"),
            ],
            matches,
        )

    def test_extract_markdown_links(self):
        text = (
            "This is text with a link [to boot dev](https://www.boot.dev) "
            "and [to youtube](https://www.youtube.com/@bootdotdev)"
        )
        matches = extract_markdown_links(text)
        self.assertListEqual(
            [
                ("to boot dev", "https://www.boot.dev"),
                ("to youtube", "https://www.youtube.com/@bootdotdev"),
            ],
            matches,
        )

    def test_extract_links_ignores_images_and_vice_versa(self):
        text = (
            "Ada ![gambar](https://example.com/pic.png) "
            "dan juga [tautan](https://example.com)"
        )
        self.assertListEqual(
            [("gambar", "https://example.com/pic.png")],
            extract_markdown_images(text),
        )
        self.assertListEqual(
            [("tautan", "https://example.com")],
            extract_markdown_links(text),
        )

    def test_extract_no_matches(self):
        text = "Teks polos biasa tanpa gambar maupun tautan."
        self.assertListEqual(
            [], extract_markdown_images(text))
        self.assertListEqual([], extract_markdown_links(text))

    def test_split_image(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE,
                         "https://i.imgur.com/zjjcJKZ.png"),
            ],
            new_nodes,
        )

    def test_split_image_single(self):
        node = TextNode(
            "![image](https://www.example.COM/IMAGE.PNG)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("image", TextType.IMAGE,
                         "https://www.example.COM/IMAGE.PNG"),
            ],
            new_nodes,
        )

    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE,
                         "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode(
                    "second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"
                ),
            ],
            new_nodes,
        )

    def test_split_links(self):
        node = TextNode(
            "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev) with text that follows",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("This is text with a link ", TextType.TEXT),
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
                TextNode(" and ", TextType.TEXT),
                TextNode(
                    "to youtube", TextType.LINK, "https://www.youtube.com/@bootdotdev"
                ),
                TextNode(" with text that follows", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_links_at_edges(self):
        node = TextNode(
            "[awal](https://example.com/1) tengah [akhir](https://example.com/2)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("awal", TextType.LINK, "https://example.com/1"),
                TextNode(" tengah ", TextType.TEXT),
                TextNode("akhir", TextType.LINK, "https://example.com/2"),
            ],
            new_nodes,
        )

    def test_split_image_and_link_combined(self):
        node = TextNode(
            "Cek ![foto](https://img.com/a.png) dan [web](https://web.com)",
            TextType.TEXT,
        )
        nodes = split_nodes_image([node])
        nodes = split_nodes_link(nodes)
        self.assertListEqual(
            [
                TextNode("Cek ", TextType.TEXT),
                TextNode("foto", TextType.IMAGE, "https://img.com/a.png"),
                TextNode(" dan ", TextType.TEXT),
                TextNode("web", TextType.LINK, "https://web.com"),
            ],
            nodes,
        )

    def test_split_untouched_nodes(self):
        nodes = [
            TextNode("Teks polos biasa", TextType.TEXT),
            TextNode("Sudah bold", TextType.BOLD),
        ]
        self.assertListEqual(nodes, split_nodes_image(nodes))
        self.assertListEqual(nodes, split_nodes_link(nodes))

    def test_text_to_textnodes(self):
        text = (
            "This is **text** with an _italic_ word and a `code block` "
            "and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) "
            "and a [link](https://boot.dev)"
        )
        nodes = text_to_textnodes(text)
        self.assertListEqual(
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("text", TextType.BOLD),
                TextNode(" with an ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(" word and a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" and an ", TextType.TEXT),
                TextNode(
                    "obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"
                ),
                TextNode(" and a ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://boot.dev"),
            ],
            nodes,
        )

    def test_text_to_textnodes_plain(self):
        text = "Just plain text without any markdown formatting."
        nodes = text_to_textnodes(text)
        self.assertListEqual(
            [TextNode(
                "Just plain text without any markdown formatting.", TextType.TEXT)],
            nodes,
        )

    def test_text_to_textnodes_multiple_same_types(self):
        text = "**Bold 1** and **Bold 2** with [link 1](https://a.com) and [link 2](https://b.com)"
        nodes = text_to_textnodes(text)
        self.assertListEqual(
            [
                TextNode("Bold 1", TextType.BOLD),
                TextNode(" and ", TextType.TEXT),
                TextNode("Bold 2", TextType.BOLD),
                TextNode(" with ", TextType.TEXT),
                TextNode("link 1", TextType.LINK, "https://a.com"),
                TextNode(" and ", TextType.TEXT),
                TextNode("link 2", TextType.LINK, "https://b.com"),
            ],
            nodes,
        )


if __name__ == "__main__":
    unittest.main()
