"""Encadré d'explication en français pour les cours rédigés en anglais.

Usage ::

    .. fr::

       Texte en français.

    .. fr:: Titre personnalisé

       Texte en français.
"""
import docutils.nodes
import docutils.parsers.rst


class French(docutils.parsers.rst.Directive):
    has_content = True
    optional_arguments = 1
    final_argument_whitespace = True

    def run(self):
        title = self.arguments[0] if self.arguments else "En français"
        node = docutils.nodes.admonition(
            "\n".join(self.content), classes=["fr"])
        node += docutils.nodes.title(title, title)
        self.state.nested_parse(self.content, self.content_offset, node)
        return [node]


def setup(app):
    app.add_directive("fr", French)
    return {
        "version": "0.1",
        "parallel_read_safe": True,
        "parallel_write_safe": True,
    }
