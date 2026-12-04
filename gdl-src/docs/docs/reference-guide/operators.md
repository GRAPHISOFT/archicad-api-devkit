---
title: Operators
old_url: https://gdl.graphisoft.com/reference-guide/operators/
wp_id: 878
---

# Operators

<a id="Operators_section"></a>  
The operators below are listed in order of decreasing precedence.  
The evaluation of an expression begins with the highest precedence operator and from left to right.

### <a id="ArithmeticalOperators_section"></a>Arithmetical Operators

<table>
<colgroup>
<col/>
<col/>
<col/></colgroup>
<tbody>
<tr>
<td>
<code>^ (or **)</code>
</td>
<td>
									Power of
								</td>
<td>
									precedence 2
								</td>
</tr>
<tr>
<td>
<code>*</code>
</td>
<td>
									Multiplication
								</td>
<td>
									precedence 3
								</td>
</tr>
<tr>
<td>
<code>/</code>
</td>
<td>
									Division
								</td>
<td>
									precedence 3
								</td>
</tr>
<tr>
<td>
<pre><b id="MOD_keyword_2.13.4.3.2.1.4.4.1.2.1">MOD</b> (or %)</pre>
</td>
<td>
									Modulo (remainder of division)<br/>
									x MOD y = x – y * INT (x/y)
								</td>
<td>
									precedence 3
								</td>
</tr>
<tr>
<td>
<code>+</code>
</td>
<td>
									Addition
								</td>
<td>
									precedence 4
								</td>
</tr>
<tr>
<td>
<code>-</code>
</td>
<td>
									Subtraction
								</td>
<td>
									precedence 4
								</td>
</tr>
</tbody>
</table>

### <a id="ArithmeticalOperators_section"></a>Note

<a id="ArithmeticalOperators_section"></a>  
+ (addition) can also be applied to string expressions: the result is the concatenation of the strings.  
The result of the ‘/’ (Division) is always a real number, while the result of the other operations depends on the type of the operands:  
if all operands are integer, the result will be integer, otherwise real.

### <a id="RelationalOperators_section"></a>Relational Operators

<table>
<colgroup>
<col/>
<col/>
<col/></colgroup>
<tbody>
<tr>
<td>
<code>=</code>
</td>
<td>
									Equal
								</td>
<td>
									precedence 5
								</td>
</tr>
<tr>
<td>
<code>&lt;</code>
</td>
<td>
									Less than
								</td>
<td>
									precedence 5
								</td>
</tr>
<tr>
<td>
<code>&gt;</code>
</td>
<td>
									Greater than
								</td>
<td>
									precedence 5
								</td>
</tr>
<tr>
<td>
<code>&lt;=</code>
</td>
<td>
									Less than or equal
								</td>
<td>
									precedence 5
								</td>
</tr>
<tr>
<td>
<code>&gt;=</code>
</td>
<td>
									Greater than or equal
								</td>
<td>
									precedence 5
								</td>
</tr>
<tr>
<td>
<code>&lt;&gt; (or #)</code>
</td>
<td>
									Not equal
								</td>
<td>
									precedence 5
								</td>
</tr>
</tbody>
</table>

### <a id="RelationalOperators_section"></a>Note

<a id="RelationalOperators_section"></a>  
These operators can be used between any two string expressions also (string comparison is case sensitive).  
The result is an integer, 1 or 0.  
There is not recommended to use the ‘=’ (Equal), ‘<=’ (Less than or equal), ‘>=’ (Greater than or equal),  
‘<>’ (or #) (Not equal) operators with real operands, as these operations can result in precision problems.

### <a id="BooleanOperators_section"></a>Boolean Operators

<table>
<colgroup>
<col/>
<col/>
<col/></colgroup>
<tbody>
<tr>
<td>
<pre><b id="AND_keyword_2.13.4.5.2.1.4.1.1.2.1">AND</b> (or &amp;)</pre>
</td>
<td>
									Logical and
								</td>
<td>
									precedence 6
								</td>
</tr>
<tr>
<td>
<pre><b id="OR_keyword_2.13.4.5.2.1.4.2.1.2.1">OR</b> (or |)</pre>
</td>
<td>
									Logical inclusive or
								</td>
<td>
									precedence 7
								</td>
</tr>
<tr>
<td>
<pre><b id="EXOR_keyword_2.13.4.5.2.1.4.3.1.2.1">EXOR</b> (or @)</pre>
</td>
<td>
									Logical exclusive or
								</td>
<td>
									precedence 8
								</td>
</tr>
</tbody>
</table>

### <a id="BooleanOperators_section"></a>Note

<a id="BooleanOperators_section"></a>  
Boolean operators work with integer numbers.  
In consequence, 0 means false, while any other number means true.  
The value of a logical expression is also integer, i.e., 1 for true and 0 for false.  
It is not recommended to use boolean operators with real operands, as these operations can result in precision problems.
