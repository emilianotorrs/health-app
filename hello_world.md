# Hello World in Every Programming Language

## 1. Python
```python
print("Hello, World!")
```

## 2. JavaScript
```javascript
console.log("Hello, World!");
```

## 3. TypeScript
```typescript
console.log("Hello, World!");
```

## 4. Java
```java
public class HelloWorld {
    public static void main(String[] args) {
        System.out.println("Hello, World!");
    }
}
```

## 5. C
```c
#include <stdio.h>
int main() {
    printf("Hello, World!\n");
    return 0;
}
```

## 6. C++
```cpp
#include <iostream>
int main() {
    std::cout << "Hello, World!" << std::endl;
    return 0;
}
```

## 7. C#
```csharp
using System;
class HelloWorld {
    static void Main() {
        Console.WriteLine("Hello, World!");
    }
}
```

## 8. Go
```go
package main

import "fmt"

func main() {
    fmt.Println("Hello, World!")
}
```

## 9. Rust
```rust
fn main() {
    println!("Hello, World!");
}
```

## 10. Ruby
```ruby
puts "Hello, World!"
```

## 11. PHP
```php
<?php
echo "Hello, World!\n";
?>
```

## 12. Swift
```swift
print("Hello, World!")
```

## 13. Kotlin
```kotlin
fun main() {
    println("Hello, World!")
}
```

## 14. Scala
```scala
object HelloWorld extends App {
    println("Hello, World!")
}
```

## 15. Haskell
```haskell
main :: IO ()
main = putStrLn "Hello, World!"
```

## 16. Lua
```lua
print("Hello, World!")
```

## 17. Perl
```perl
print "Hello, World!\n";
```

## 18. R
```r
cat("Hello, World!\n")
```

## 19. MATLAB / Octave
```matlab
disp('Hello, World!')
```

## 20. Bash / Shell
```bash
echo "Hello, World!"
```

## 21. PowerShell
```powershell
Write-Host "Hello, World!"
```

## 22. Assembly (x86 NASM, Linux)
```asm
section .data
    msg db "Hello, World!", 0xA
    len equ $ - msg

section .text
    global _start

_start:
    mov eax, 4
    mov ebx, 1
    mov ecx, msg
    mov edx, len
    int 0x80
    mov eax, 1
    xor ebx, ebx
    int 0x80
```

## 23. Fortran
```fortran
program hello
    print *, "Hello, World!"
end program hello
```

## 24. COBOL
```cobol
IDENTIFICATION DIVISION.
PROGRAM-ID. HELLO-WORLD.
PROCEDURE DIVISION.
    DISPLAY "Hello, World!".
    STOP RUN.
```

## 25. Pascal
```pascal
program HelloWorld;
begin
    writeln('Hello, World!');
end.
```

## 26. Ada
```ada
with Ada.Text_IO;
procedure Hello_World is
begin
    Ada.Text_IO.Put_Line("Hello, World!");
end Hello_World;
```

## 27. Elixir
```elixir
IO.puts("Hello, World!")
```

## 28. Erlang
```erlang
-module(hello).
-export([hello/0]).

hello() ->
    io:format("Hello, World!~n").
```

## 29. Clojure
```clojure
(println "Hello, World!")
```

## 30. F#
```fsharp
printfn "Hello, World!"
```

## 31. OCaml
```ocaml
print_endline "Hello, World!"
```

## 32. Dart
```dart
void main() {
    print("Hello, World!");
}
```

## 33. Julia
```julia
println("Hello, World!")
```

## 34. Nim
```nim
echo "Hello, World!"
```

## 35. Crystal
```crystal
puts "Hello, World!"
```

## 36. Zig
```zig
const std = @import("std");

pub fn main() !void {
    const stdout = std.io.getStdOut().writer();
    try stdout.print("Hello, World!\n", .{});
}
```

## 37. D
```d
import std.stdio;
void main() {
    writeln("Hello, World!");
}
```

## 38. Groovy
```groovy
println "Hello, World!"
```

## 39. Objective-C
```objc
#import <Foundation/Foundation.h>
int main() {
    NSLog(@"Hello, World!");
    return 0;
}
```

## 40. LISP (Common Lisp)
```lisp
(format t "Hello, World!~%")
```

## 41. Scheme
```scheme
(display "Hello, World!")
(newline)
```

## 42. Racket
```racket
#lang racket
(displayln "Hello, World!")
```

## 43. Prolog
```prolog
:- initialization(main).
main :- write('Hello, World!'), nl.
```

## 44. Tcl
```tcl
puts "Hello, World!"
```

## 45. VHDL
```vhdl
library IEEE;
use IEEE.STD_LOGIC_1164.ALL;

entity HelloWorld is
end HelloWorld;

architecture Behavioral of HelloWorld is
begin
    process
    begin
        report "Hello, World!";
        wait;
    end process;
end Behavioral;
```

## 46. Verilog
```verilog
module hello;
    initial begin
        $display("Hello, World!");
        $finish;
    end
endmodule
```

## 47. SQL
```sql
SELECT 'Hello, World!';
```

## 48. PL/SQL
```plsql
BEGIN
    DBMS_OUTPUT.PUT_LINE('Hello, World!');
END;
/
```

## 49. COBOL (free format)
```cobol
>>SOURCE FREE
IDENTIFICATION DIVISION.
PROGRAM-ID. HELLO.
PROCEDURE DIVISION.
    DISPLAY "Hello, World!"
    STOP RUN.
```

## 50. AWK
```awk
BEGIN { print "Hello, World!" }
```

## 51. Sed
```sed
# Sed doesn't traditionally print, but via echo piping:
# echo "" | sed 's/.*/Hello, World!/'
```

## 52. Brainfuck
```brainfuck
++++++++++[>+++++++>++++++++++>+++>+<<<<-]>++.>+.+++++++..+++.>++.<<+++++++++++++++.>.+++.------.--------.>+.>.
```

## 53. Whitespace
```
(Whitespace program — spaces/tabs/newlines encode the instructions to print "Hello, World!")
```

## 54. Malbolge
```
(Malbolge is an esoteric language — "Hello World" requires a pre-computed program)
('&%:9]!~}|z2Vxwv-,POqponl$Hjig%eB@@>}=<M:9wv6WsU2T|nm-,jcL(I&%$#"
```

## 55. Befunge
```befunge
"!dlroW ,olleH">:#,_@
```

## 56. INTERCAL
```intercal
DO ,1 <- #13
PLEASE DO ,1 SUB #1 <- #238
DO ,1 SUB #2 <- #108
DO ,1 SUB #3 <- #112
DO ,1 SUB #4 <- #0
DO ,1 SUB #5 <- #64
DO ,1 SUB #6 <- #194
DO ,1 SUB #7 <- #48
PLEASE DO ,1 SUB #8 <- #22
DO ,1 SUB #9 <- #248
DO ,1 SUB #10 <- #168
DO ,1 SUB #11 <- #24
DO ,1 SUB #12 <- #16
DO ,1 SUB #13 <- #162
PLEASE READ OUT ,1
PLEASE GIVE UP
```

## 57. LOLCODE
```lolcode
HAI 1.2
VISIBLE "Hello, World!"
KTHXBYE
```

## 58. Rockstar
```rockstar
Shout "Hello, World!"
```

## 59. Shakespeare Programming Language (SPL)
```spl
The Tragedy of Hello World.

Romeo, a young man.
Juliet, a young woman.

Act I: The Only Act.
Scene I: The Only Scene.

[Enter Romeo and Juliet]

Romeo:
  You are as beautiful as the sum of a large proud kingdom and a golden flower!

Juliet:
  Speak your mind!

[Exeunt]
```

## 60. Chef
```chef
Hello World Souffle.

Ingredients.
72 g haricot beans
101 eggs
108 g lard
111 cups oil
44 g beets
32 zucchinis
87 g walnuts
114 g rice
100 g dijon mustard
33 potatoes
10 ml water

Method.
Put haricot beans into the mixing bowl.
Put eggs into the mixing bowl.
Put lard into the mixing bowl.
Put lard into the mixing bowl.
Put oil into the mixing bowl.
Put beets into the mixing bowl.
Put walnuts into the mixing bowl.
Put oil into the mixing bowl.
Put rice into the mixing bowl.
Put lard into the mixing bowl.
Put dijon mustard into the mixing bowl.
Put eggs into the mixing bowl.
Put haricot beans into the mixing bowl.
Liquify contents of the mixing bowl.
Pour contents of the mixing bowl into the baking dish.

Serves 1.
```

## 61. Piet
```
(Piet is a visual language using colored pixel art — too large to display as text, but "Hello World" is a well-known Piet program rendered as an image)
```

## 62. GDScript (Godot)
```gdscript
func _ready():
    print("Hello, World!")
```

## 63. Solidity (Ethereum)
```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract HelloWorld {
    function hello() public pure returns (string memory) {
        return "Hello, World!";
    }
}
```

## 64. Move (Sui/Aptos)
```move
module hello::world {
    use std::debug;

    public fun hello() {
        debug::print(&b"Hello, World!");
    }
}
```

## 65. WebAssembly (WAT)
```wat
(module
  (import "env" "print" (func $print (param i32 i32)))
  (memory 1)
  (data (i32.const 0) "Hello, World!")
  (func (export "main")
    i32.const 0
    i32.const 13
    call $print
  )
)
```

## 66. GLSL (Shader)
```glsl
// Fragment shader — outputs a color; "Hello World" is typically done via texture/debug
void main() {
    // Hello, World! (conceptually — shaders output pixels, not text)
    gl_FragColor = vec4(1.0, 1.0, 1.0, 1.0);
}
```

## 67. HCL (Terraform)
```hcl
output "hello" {
  value = "Hello, World!"
}
```

## 68. Nix
```nix
{ pkgs ? import <nixpkgs> {} }:
pkgs.writeShellScriptBin "hello" ''
  echo "Hello, World!"
''
```

## 69. YAML (as data)
```yaml
message: "Hello, World!"
```

## 70. TOML (as data)
```toml
message = "Hello, World!"
```

## 71. JSON (as data)
```json
{ "message": "Hello, World!" }
```

## 72. XML
```xml
<?xml version="1.0"?>
<message>Hello, World!</message>
```

## 73. HTML
```html
<!DOCTYPE html>
<html>
  <body>Hello, World!</body>
</html>
```

## 74. CSS (content property)
```css
body::before {
    content: "Hello, World!";
}
```

## 75. LaTeX
```latex
\documentclass{article}
\begin{document}
Hello, World!
\end{document}
```

## 76. Markdown
```markdown
Hello, World!
```

## 77. Vim Script
```vim
echo "Hello, World!"
```

## 78. Emacs Lisp
```elisp
(message "Hello, World!")
```

## 79. ActionScript
```actionscript
trace("Hello, World!");
```

## 80. CoffeeScript
```coffeescript
console.log "Hello, World!"
```

## 81. Elm
```elm
import Html exposing (text)

main =
    text "Hello, World!"
```

## 82. PureScript
```purescript
module Main where

import Effect.Console (log)
import Effect (Effect)

main :: Effect Unit
main = log "Hello, World!"
```

## 83. ReasonML / ReScript
```rescript
Js.log("Hello, World!")
```

## 84. Idris
```idris
module Main

main : IO ()
main = putStrLn "Hello, World!"
```

## 85. Agda
```agda
module Hello where

open import IO

main : Main
main = run (putStrLn "Hello, World!")
```

## 86. Coq
```coq
Require Import Coq.Strings.String.
Compute "Hello, World!".
```

## 87. Lean
```lean
#eval "Hello, World!"
```

## 88. Isabelle
```isabelle
value "''Hello, World!''"
```

## 89. Miranda
```miranda
main = putStr "Hello, World!\n"
```

## 90. Mercury
```mercury
:- module hello.
:- interface.
:- import_module io.
:- pred main(io::di, io::uo) is det.
:- implementation.
main(!IO) :-
    io.write_string("Hello, World!\n", !IO).
```

## 91. Eiffel
```eiffel
class HELLO_WORLD
    create make
feature
    make
        do
            print("Hello, World!%N")
        end
end
```

## 92. Smalltalk
```smalltalk
Transcript showCrLf: 'Hello, World!'.
```

## 93. Self
```self
'Hello, World!' printLine.
```

## 94. Io
```io
"Hello, World!" println
```

## 95. Factor
```factor
"Hello, World!" print
```

## 96. Forth
```forth
." Hello, World!" CR
```

## 97. Rexx
```rexx
say "Hello, World!"
```

## 98. BASIC
```basic
10 PRINT "Hello, World!"
20 END
```

## 99. QBasic
```qbasic
PRINT "Hello, World!"
```

## 100. Visual Basic
```vb
Module HelloWorld
    Sub Main()
        Console.WriteLine("Hello, World!")
    End Sub
End Module
```

## 101. VBScript
```vbscript
MsgBox "Hello, World!"
```

## 102. AutoHotkey
```ahk
MsgBox, Hello, World!
```

## 103. AppleScript
```applescript
display dialog "Hello, World!"
```

## 104. Batch (Windows CMD)
```batch
@echo off
echo Hello, World!
```

## 105. Makefile
```makefile
all:
	@echo "Hello, World!"
```

## 106. Dockerfile (as entrypoint)
```dockerfile
FROM alpine
CMD ["echo", "Hello, World!"]
```

## 107. NGINX Config (response)
```nginx
location / {
    return 200 "Hello, World!\n";
}
```

## 108. Regex (match)
```regex
Hello, World!
```

## 109. GraphQL
```graphql
{
  hello
}
# Returns: { "data": { "hello": "Hello, World!" } }
```

## 110. Gherkin / Cucumber
```gherkin
Feature: Hello World
  Scenario: Print greeting
    Given the program starts
    Then the output is "Hello, World!"
```

## 111. Logo
```logo
PRINT [Hello, World!]
```

## 112. PostScript
```postscript
(Hello, World!) =
```

## 113. Gnuplot
```gnuplot
set label "Hello, World!" at 0,0
set terminal dumb
plot 1/0 notitle
```

## 114. bc (calculator)
```bc
print "Hello, World!\n"
```

## 115. dc (reverse-polish calculator)
```dc
[Hello, World!]p
```

## 116. awk (one-liner)
```awk
BEGIN { print "Hello, World!" }
```

## 117. m4 (macro processor)
```m4
Hello, World!
```

## 118. Nasm (64-bit Linux)
```nasm
section .data
    msg db "Hello, World!", 10
    msglen equ $ - msg

section .text
    global _start

_start:
    mov rax, 1
    mov rdi, 1
    mov rsi, msg
    mov rdx, msglen
    syscall
    mov rax, 60
    xor rdi, rdi
    syscall
```

## 119. ARM Assembly
```asm
.section .data
msg:    .ascii "Hello, World!\n"
len = . - msg

.section .text
.global _start

_start:
    mov r0, #1
    ldr r1, =msg
    ldr r2, =len
    mov r7, #4
    swi 0
    mov r0, #0
    mov r7, #1
    swi 0
```

## 120. RISC-V Assembly
```asm
.section .rodata
hello: .string "Hello, World!\n"

.section .text
.global _start

_start:
    li a0, 1
    la a1, hello
    li a2, 14
    li a7, 64
    ecall
    li a0, 0
    li a7, 93
    ecall
```

## 121. Haxe
```haxe
class Main {
    static function main() {
        trace("Hello, World!");
    }
}
```

## 122. Hy (Lisp-flavored Python)
```hy
(print "Hello, World!")
```

## 123. Jython
```python
print "Hello, World!"
```

## 124. Squirrel
```squirrel
print("Hello, World!\n");
```

## 125. Pike
```pike
int main() {
    write("Hello, World!\n");
    return 0;
}
```

## 126. Pony
```pony
actor Main
    new create(env: Env) =>
        env.out.print("Hello, World!")
```

## 127. Red
```red
Red []
print "Hello, World!"
```

## 128. Rebol
```rebol
print "Hello, World!"
```

## 129. Ring
```ring
see "Hello, World!" + nl
```

## 130. Wren
```wren
System.print("Hello, World!")
```

## 131. Opa
```opa
Server.start(
  Server.http,
  { title: "Hello", page: function() { <h1>Hello, World!</h1> } }
)
```

## 132. Hack
```hack
<?hh
echo "Hello, World!\n";
```

## 133. CFML (ColdFusion)
```cfml
<cfoutput>Hello, World!</cfoutput>
```

## 134. JSP
```jsp
<%= "Hello, World!" %>
```

## 135. ASP (Classic)
```asp
<% Response.Write("Hello, World!") %>
```

## 136. Velocity (Apache)
```velocity
Hello, World!
```

## 137. Jinja2
```jinja2
{{ "Hello, World!" }}
```

## 138. Mustache
```mustache
{{greeting}}
```

## 139. Handlebars
```handlebars
{{message}}
```

## 140. ERB (Ruby templating)
```erb
<%= "Hello, World!" %>
```

## 141. Mako
```mako
${"Hello, World!"}
```

## 142. Twig
```twig
{{ "Hello, World!" }}
```

## 143. Blade (Laravel)
```blade
{{ "Hello, World!" }}
```

## 144. Pug / Jade
```pug
| Hello, World!
```

## 145. Haml
```haml
= "Hello, World!"
```

## 146. Slim
```slim
= "Hello, World!"
```

## 147. EEx (Elixir)
```eex
<%= "Hello, World!" %>
```

## 148. HEEx (Phoenix)
```heex
<%= "Hello, World!" %>
```

## 149. Nunjucks
```nunjucks
{{ "Hello, World!" }}
```

## 150. Liquid (Shopify)
```liquid
{{ "Hello, World!" }}
```
