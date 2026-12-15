"""Small VEX lexer for snippets; syntax coloring, not a compiler."""
from pygments.lexer import RegexLexer, words
from pygments.token import Comment, Keyword, Name, Number, Operator, Punctuation, String, Text

__all__ = ['VexLexer']

class VexLexer(RegexLexer):
    name = 'VEX'
    aliases = ['vex']
    filenames = ['*.vfl']
    tokens = {
        'root': [
            (r'\s+', Text),
            (r'//[^\n]*', Comment.Single),
            (r'/\*', Comment.Multiline, 'comment'),
            (r'#[^\n]*', Comment.Preproc),
            (r'"(?:\\.|[^"\\])*"', String.Double),
            (r'\b(?:[fivsp234u]\[\]|[fivsp234u])?@[A-Za-z_]\w*', Name.Variable),
            (r'@[A-Za-z_]\w*', Name.Variable),
            (words(('if', 'else', 'for', 'foreach', 'while', 'do', 'return', 'break', 'continue', 'export', 'function', 'struct'), suffix=r'\b'), Keyword),
            (words(('int', 'float', 'vector', 'vector2', 'vector4', 'matrix', 'matrix2', 'matrix3', 'string', 'void', 'dict'), suffix=r'\b'), Keyword.Type),
            (r'\b\d+(?:\.\d*)?(?:[eE][+-]?\d+)?', Number),
            (r'[A-Za-z_]\w*(?=\s*\()', Name.Function),
            (r'[A-Za-z_]\w*', Name),
            (r'[+*/%=!<>&|^~?:-]', Operator),
            (r'[{}\[\]();,.]', Punctuation),
        ],
        'comment': [(r'\*/', Comment.Multiline, '#pop'), (r'[^*]+|\*', Comment.Multiline)],
    }
