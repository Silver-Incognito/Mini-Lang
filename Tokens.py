
from dataclasses import dataclass
from enum import Enum, auto

class TokenType(Enum):
    #keywords
    INT = auto()
    FLOAT = auto()
    IF = auto()
    ELSE = auto()
    WHILE = auto()
    ABDUCT = auto()
    BEAM = auto()

    #Identifiers and Literals 
    IDENT = auto()
    INT_LIT = auto()
    FLOAT_LIT = auto()

    #Arithmetic Operators
    PLUS = auto()
    MINUS = auto()
    STAR = auto()
    SLASH = auto()

    #Comparison operators
    EQ = auto() # ==
    NEQ = auto() # !=
    LT = auto() # <
    LTE = auto() # <=
    GT = auto() # >
    GTE = auto() # >=

    # assignment and delimiters 
    ASSIGN = auto() # =
    TILDE = auto() # ~
    LPAREN = auto() # (
    RPAREN = auto() # )
    LBRACE = auto() # {
    RBRACE = auto() # }

    #end of file 
    EOF = auto() 

KEYWORDS: dict[str, TokenType] = {
    "int": TokenType.INT,
    "float": TokenType.FLOAT,
    "if": TokenType.IF,
    "else": TokenType.ELSE,
    "while": TokenType.WHILE,
    "abduct": TokenType.ABDUCT,
    "beam": TokenType.BEAM

}

@dataclass
class Token:
    type: TokenType
    lexeme: str
    line: int 
    col: int 


class LexerError(Exception):
    def __init__(self, message:str, line:int, col:int):
        super().__init__(f"Lexical error at line {line} column {col}: {message}")
        self.line = line 
        self.col = col