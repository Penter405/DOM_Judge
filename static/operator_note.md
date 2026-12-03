# 優先順序（Precedence）：決定哪種 operator 先結合。
# 結合方向（Associativity）：同一優先順序的 operator 如何結合。
## &emsp;&emsp; default is left first , and then right
## &emsp;&emsp; if a ** b ** c,  that will be right one ** do first
## &emsp;&emsp; if we got a < b < c < d  , that will be (a < b) and (b < c) ..
## &emsp;&emsp; if we got ~x  +x -x these pre operator, that is right to left , like ~-3  -> ~(-3)

# ---------------------------------------------------------------------------------------------------------------------
# every( 'and' > 'or')
## &emsp;&emsp; '&' > '|'
## &emsp;&emsp; 'and' > 'or'
## &emsp;&emsp; (['>> , <<' ]() __['not']() ) _________'and' _________['^']() _______'or'

# note: put ~ at math level but it is  bit( '~' > bit)
# () > object action > math > bit > compare > logic > else thing
# ---------------------------------------------------------------------------------------------------------------------
## math
### &emsp;&emsp; **
### &emsp;&emsp; + - ~   &emsp;&emsp; // ~x = -(x + 1)  &emsp;&emsp; //  x=5   -(5+1)-> -6  &emsp;&emsp; //  x=-7  -(-7+1)=6
### &emsp;&emsp;* / // %
### &emsp;&emsp;+ -
# ---------------------------------------------------------------------------------------------------------------------
## bit
### &emsp;&emsp; >>   <<
### &emsp;&emsp; & &emsp; --> &emsp; ^ &emsp; --> &emsp; |
# ---------------------------------------------------------------------------------------------------------------------
## compare 
### &emsp;&emsp; (== != >= ...  and we got 'is in')    they are equal
# ---------------------------------------------------------------------------------------------------------------------
## logic
### &emsp;&emsp; not &emsp; --> &emsp; and &emsp; --> &emsp; or
# ---------------------------------------------------------------------------------------------------------------------
## else thing
### &emsp;&emsp; a if cheak() else b
### &emsp;&emsp; lambda
### &emsp;&emsp; a:=b ( a=b, return value of a)