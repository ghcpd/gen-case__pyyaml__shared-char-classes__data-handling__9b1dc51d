
"""
Shared YAML character class definitions.

This module provides character classifications and escape sequence mappings
used by both the Pygments-based YAML lexer and the core YAML emitter.
Centralizing these definitions ensures consistency across components
and makes it easier to maintain YAML spec compliance.
"""

import re

# YAML line break characters (CR is normalized by the reader stage,
# so it is not included here)
LINE_BREAK_CHARS = '\n\x85\u2028\u2029'

# Full set of YAML whitespace characters
WHITESPACE_CHARS = '\0 \t\r\n\x85\u2028\u2029'

# Characters that always act as flow indicators at the start of a scalar
FLOW_INDICATORS_LEADING = frozenset('#,[]{}&*!|>\'"%%@`')

# Characters that always act as flow indicators within a scalar (non-leading)
FLOW_INDICATORS_INNER = frozenset(',?[]{}')

# Context-dependent indicator characters within a scalar.
# Maps character -> condition name for when it becomes a block indicator.
# 'preceded_by_whitespace': indicator only when preceded by whitespace
# 'followed_by_whitespace': indicator only when followed by whitespace
#
# Note: these characters always set flow_indicators = True regardless of
# context; the condition only governs when block_indicators is also set.
CONTEXT_DEPENDENT_INDICATORS = {
    ':': 'followed_by_whitespace',
    '#': 'followed_by_whitespace',
}

# Escape sequence mappings for double-quoted YAML scalars.
# Maps the actual character to its single-letter escape code.
ESCAPE_CODES = {
    '\0':       '0',
    '\x07':     'a',
    '\x08':     'b',
    '\x09':     't',
    '\x0A':     'n',
    '\x0B':     'v',
    '\x0C':     'f',
    '\x0D':     'r',
    '\x1B':     'e',
    '\"':       '\"',
    '\\':       '\\',
    '\x85':     'N',
    '\xA0':     '_',
    '\u2028':   'L',
    '\u2029':   'P',
}

# Reverse mapping: escape letter -> actual character
ESCAPE_CHARS = {v: k for k, v in ESCAPE_CODES.items()}

# All valid single-letter escape codes (for regex building)
ESCAPE_LETTERS = ''.join(sorted(set(ESCAPE_CODES.values())))


def _regex_escape_for_char_class(ch):
    """Escape a character for safe inclusion in a regex character class."""
    if ch in r'\]-^':
        return '\\' + ch
    return ch


def build_escape_regex():
    """
    Build a regex pattern string that matches all valid YAML escape sequences
    in double-quoted scalars.

    Returns a pattern matching:
    - Single-character escapes: \\0, \\a, \\b, \\t, etc.
    - Literal tab/newline after backslash (YAML spec allows these)
    - 2-digit hex escapes: \\xNN
    - 4-digit unicode escapes: \\uNNNN
    - 8-digit unicode escapes: \\UNNNNNNNN
    """
    # Build the character class for single-char escapes
    class_chars = set()
    for code in ESCAPE_CODES.values():
        class_chars.add(code)
    # Also include literal whitespace variants that YAML allows
    class_chars.add(' ')
    class_chars.add('\t')
    class_chars.add('\n')

    escaped_chars = ''.join(
        _regex_escape_for_char_class(ch) for ch in sorted(class_chars)
    )

    # Combined pattern: single-char escapes, hex, unicode-16, unicode-32
    pattern = (
        r'\\[' + escaped_chars + r']'
        r'|\\x[0-9A-Fa-f]{2}'
        r'|\\u[0-9A-Fa-f]{4}'
        r'|\\U[0-9A-Fa-f]{8}'
    )
    return pattern


# ---------------------------------------------------------------------------
# Implicit resolver patterns for YAML scalar types.
# These are used by both the Pygments lexer (for type-aware highlighting)
# and the core resolver (for implicit tag resolution).
# Patterns are defined here in single-line form; they are equivalent to the
# original multi-line re.X patterns in the resolver module.
# ---------------------------------------------------------------------------

import re

IMPLICIT_BOOL_RE = re.compile(
    r'^(?:yes|Yes|YES|no|No|NO'
    r'|true|True|TRUE|false|False|FALSE'
    r'|on|On|ON|off|Off|OFF)$'
)
IMPLICIT_BOOL_FIRST = list('yYnNtTfFoO')

IMPLICIT_FLOAT_RE = re.compile(
    r'^(?:[-+]?(?:[0-9][0-9_]*)\.[0-9_]*(?:[eE][-+][0-9]+)?'
    r'|\.[0-9][0-9_]*(?:[eE][-+][0-9]+)?'
    r'|[-+]?[0-9][0-9_]*(?::[0-5]?[0-9])+\.[0-9_]*'
    r'|[-+]?\.(?:inf|Inf|INF)'
    r'|\.(?:nan|NaN|NAN))$'
)
IMPLICIT_FLOAT_FIRST = list('-+0123456789.')

IMPLICIT_INT_RE = re.compile(
    r'^(?:[-+]?0b[0-1_]+'
    r'|[-+]?0[0-7_]+'
    r'|[-+]?(?:0|[1-9][0-9_]*)'
    r'|[-+]?0x[0-9a-fA-F_]+'
    r'|[-+]?[1-9][0-9_]*(?::[0-5]?[0-9])+)$'
)
IMPLICIT_INT_FIRST = list('-+0123456789')

IMPLICIT_MERGE_RE = re.compile(r'^(?:<<)$')
IMPLICIT_MERGE_FIRST = ['<']

IMPLICIT_NULL_RE = re.compile(r'^(?:~|null|Null|NULL)$')
IMPLICIT_NULL_FIRST = ['~', 'n', 'N', '']

IMPLICIT_TIMESTAMP_RE = re.compile(
    r'^(?:[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]'
    r'|[0-9][0-9][0-9][0-9] -[0-9][0-9]? -[0-9][0-9]?'
    r' (?:[Tt]|[ \t]+)[0-9][0-9]?'
    r' :[0-9][0-9] :[0-9][0-9] (?:\.[0-9]*)?'
    r' (?:[ \t]*(?:Z|[-+][0-9][0-9]?(?::[0-9][0-9])?))?)$'
)
IMPLICIT_TIMESTAMP_FIRST = list('0123456789')

IMPLICIT_VALUE_RE = re.compile(r'^(?:=)$')
IMPLICIT_VALUE_FIRST = ['=']

IMPLICIT_YAML_RE = re.compile(r'^(?:!|&|\*)$')
IMPLICIT_YAML_FIRST = list('!&*')
