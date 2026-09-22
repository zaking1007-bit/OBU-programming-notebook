# OBU-programming-notebook
<h1>Python String Operations Lab Study Guide</h1>

<p>This study guide summarizes the important Python concepts used in the <em>String Operations &amp; Interactive Menu Application</em> project. The goal of the project is to practice string manipulation, functions, return values, input/output separation, conditionals, loops, and menu-based program design.</p>

<blockquote>
  <strong>Important:</strong> This guide explains the concepts used in the project. It is not a completed solution to the assignment. Use it to understand how to write and debug your own functions.
</blockquote>

<hr>

<h2>1. Functions</h2>
<p>A function is a reusable block of code that performs one specific task. Functions help organize a program into smaller, easier-to-test pieces.</p>

<h3>Basic Function Structure</h3>
<pre><code class="language-python">def describe_pet(animal, name):
    message = f"My {animal} is named {name}."
    return message
</code></pre>
<p>In this example:</p>
<ul>
  <li><code>def</code> starts a function definition.</li>
  <li><code>describe_pet</code> is the function name.</li>
  <li><code>animal</code> and <code>name</code> are parameters.</li>
  <li><code>return</code> sends a value back to whoever called the function.</li>
</ul>

<h3>Calling a Function</h3>
<pre><code class="language-python">result = describe_pet("dog", "Buddy")
print(result)
</code></pre>
<p><strong>Output:</strong> <code>My dog is named Buddy.</code></p>

<hr>

<h2>2. Parameters and Arguments</h2>
<p>Parameters are variable names listed in the function definition. Arguments are the actual values passed into the function when it is called.</p>
<pre><code class="language-python">def add_numbers(a, b):
    return a + b

answer = add_numbers(3, 5)
</code></pre>
<ul>
  <li><code>a</code> and <code>b</code> are parameters.</li>
  <li><code>3</code> and <code>5</code> are arguments.</li>
</ul>
<p><strong>Avoid hardcoding:</strong> If a function receives parameters, do not replace them with fixed values inside the function. The function should work for many inputs, not just one example.</p>

<hr>

<h2>3. Return Values vs. Print Statements</h2>
<p>A common beginner mistake is confusing <code>return</code> and <code>print()</code>.</p>

<table>
  <thead>
    <tr>
      <th>Concept</th>
      <th>Meaning</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>return</code></td>
      <td>Sends a value back from a function so it can be tested or reused.</td>
    </tr>
    <tr>
      <td><code>print()</code></td>
      <td>Displays text to the console for the user to see.</td>
    </tr>
  </tbody>
</table>

<h3>Example</h3>
<pre><code class="language-python">def make_label(item):
    return f"Item: {item}"

label = make_label("Notebook")
print(label)
</code></pre>
<p>The function returns the label. The separate <code>print()</code> displays it.</p>

<hr>

<h2>4. Pure Functions</h2>
<p>A pure function gets all needed information from its parameters and returns a result. It does not ask for input and does not print output.</p>

<h3>Pure Function Example</h3>
<pre><code class="language-python">def square_number(number):
    return number * number
</code></pre>

<h3>Not Pure</h3>
<pre><code class="language-python">def square_number():
    number = int(input("Enter a number: "))
    print(number * number)
</code></pre>
<p>The second version is harder to test because it depends on interactive user input and prints instead of returning.</p>

<hr>

<h2>5. Strings</h2>
<p>A string is text data in Python. Strings are written inside quotes.</p>
<pre><code class="language-python">word = "Python"
sentence = "Strings are useful."
</code></pre>
<p>Strings can contain letters, numbers, spaces, punctuation, and symbols.</p>

<hr>

<h2>6. String Indexing</h2>
<p>Indexing lets you access one character from a string. Python indexes start at <code>0</code>.</p>
<pre><code class="language-python">word = "tiger"
first = word[0]    # "t"
second = word[1]   # "i"
last = word[-1]    # "r"
</code></pre>
<p><strong>Empty string warning:</strong> Indexing an empty string causes an error. Always check that a string has characters before using <code>[0]</code> or <code>[-1]</code>.</p>

<h3>Safe Indexing Pattern</h3>
<pre><code class="language-python">nickname = "Ace"

if nickname:
    first_letter = nickname[0]
else:
    first_letter = ""
</code></pre>

<hr>

<h2>7. String Slicing</h2>
<p>Slicing gets part of a string. The basic format is <code>string[start:stop:step]</code>.</p>
<ul>
  <li><code>start</code>: where the slice begins.</li>
  <li><code>stop</code>: where the slice ends (not included).</li>
  <li><code>step</code>: how far to move each time.</li>
</ul>

<h3>Examples</h3>
<pre><code class="language-python">word = "notebook"

part = word[0:4]       # "note"
skip = word[::2]       # every second character
backward = word[::-1]  # reversed string
</code></pre>

<hr>

<h2>8. Common String Methods</h2>
<p>String methods are built-in actions that can be performed on strings.</p>

<table>
  <thead>
    <tr>
      <th>Method</th>
      <th>Meaning</th>
      <th>Example</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>.strip()</code></td>
      <td>Removes leading and trailing whitespace.</td>
      <td><code>" cat ".strip()</code> gives <code>"cat"</code></td>
    </tr>
    <tr>
      <td><code>.title()</code></td>
      <td>Capitalizes the first letter of each word.</td>
      <td><code>"red fox".title()</code> gives <code>"Red Fox"</code></td>
    </tr>
    <tr>
      <td><code>.capitalize()</code></td>
      <td>Capitalizes the first character and lowercases the rest.</td>
      <td><code>"hELLO".capitalize()</code> gives <code>"Hello"</code></td>
    </tr>
    <tr>
      <td><code>.upper()</code></td>
      <td>Converts letters to uppercase.</td>
      <td><code>"hello".upper()</code> gives <code>"HELLO"</code></td>
    </tr>
    <tr>
      <td><code>.lower()</code></td>
      <td>Converts letters to lowercase.</td>
      <td><code>"HELLO".lower()</code> gives <code>"hello"</code></td>
    </tr>
    <tr>
      <td><code>.count()</code></td>
      <td>Counts how many times a substring appears.</td>
      <td><code>"banana".count("a")</code> gives <code>3</code></td>
    </tr>
    <tr>
      <td><code>.find()</code></td>
      <td>Finds the first index of a substring, or -1 if not found.</td>
      <td><code>"window".find("do")</code> gives <code>3</code></td>
    </tr>
    <tr>
      <td><code>.replace()</code></td>
      <td>Replaces one substring with another.</td>
      <td><code>"a-b-c".replace("-", " ")</code></td>
    </tr>
    <tr>
      <td><code>.split()</code></td>
      <td>Breaks a string into a list.</td>
      <td><code>"red blue".split()</code> gives <code>["red", "blue"]</code></td>
    </tr>
    <tr>
      <td><code>.join()</code></td>
      <td>Combines a list of strings into one string.</td>
      <td><code>"-".join(["a", "b"])</code> gives <code>"a-b"</code></td>
    </tr>
  </tbody>
</table>

<hr>

<h2>9. The len() Function</h2>
<p><code>len()</code> returns the number of characters in a string. Spaces and punctuation count as characters.</p>
<pre><code class="language-python">text = "Hi Sam!"
length = len(text)  # 7 characters: H, i, [space], S, a, m, !
</code></pre>

<hr>

<h2>10. Counting Spaces and Non-Space Characters</h2>
<p>To count spaces, use <code>.count(" ")</code>. To calculate length without spaces, subtract the number of spaces from the total length.</p>
<pre><code class="language-python">phrase = "red bird"
total = len(phrase)            # 8
spaces = phrase.count(" ")     # 1
without_spaces = total - spaces # 7
</code></pre>

<hr>

<h2>11. F-Strings</h2>
<p>F-strings let you insert variable values into strings.</p>
<pre><code class="language-python">name = "Mia"
age = 19
message = f"{name} is {age} years old."
# "Mia is 19 years old."
</code></pre>

<hr>

<h2>12. Newline Characters</h2>
<p>The newline character <code>\n</code> moves output to the next line inside a string.</p>
<pre><code class="language-python">message = "Line One\nLine Two\nLine Three"
</code></pre>

<hr>

<h2>13. Conditional Statements</h2>
<p>Conditionals let a program make decisions from top to bottom.</p>
<pre><code class="language-python">temperature = 75

if temperature &gt;= 80:
    result = "hot"
elif temperature &gt;= 60:
    result = "warm"
else:
    result = "cold"
</code></pre>

<hr>

<h2>14. Truthy and Falsey Values</h2>
<p>Non-empty strings are truthy; the empty string <code>""</code> is falsey.</p>
<pre><code class="language-python">word = "cloud"

if word:
    result = "The string has characters."
else:
    result = "The string is empty."
</code></pre>

<hr>

<h2>15. Loops</h2>
<p>Loops repeat code. String programs often use loops to examine characters one at a time.</p>

<h3>For Loop Over Characters</h3>
<pre><code class="language-python">word = "robot"

for character in word:
    print(character)
</code></pre>

<h3>While Loop</h3>
<pre><code class="language-python">count = 3

while count &gt; 0:
    print(count)
    count = count - 1
</code></pre>

<hr>

<h2>16. Input Validation</h2>
<p>Input validation checks user input before using it to avoid crashes.</p>
<pre><code class="language-python">choice = "2"

if choice.isdigit():
    number = int(choice)
else:
    number = None
</code></pre>

<hr>

<h2>17. Useful Character-Checking Methods</h2>

<table>
  <thead>
    <tr>
      <th>Method</th>
      <th>Meaning</th>
      <th>Example</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>.isalpha()</code></td>
      <td>Checks whether all characters are letters.</td>
      <td><code>"abc".isalpha()</code> is <code>True</code></td>
    </tr>
    <tr>
      <td><code>.isdigit()</code></td>
      <td>Checks whether all characters are digits.</td>
      <td><code>"123".isdigit()</code> is <code>True</code></td>
    </tr>
    <tr>
      <td><code>.isalnum()</code></td>
      <td>Checks whether all characters are letters or numbers.</td>
      <td><code>"abc123".isalnum()</code> is <code>True</code></td>
    </tr>
    <tr>
      <td><code>.isspace()</code></td>
      <td>Checks whether all characters are whitespace.</td>
      <td><code>" ".isspace()</code> is <code>True</code></td>
    </tr>
  </tbody>
</table>

<hr>

<h2>18. Lists</h2>
<p>A list stores multiple values in one variable.</p>
<pre><code class="language-python">colors = ["red", "green", "blue"]

for color in colors:
    print(color)
</code></pre>

<hr>

<h2>19. Splitting and Joining Strings</h2>
<p><code>.split()</code> turns a string into a list. <code>.join()</code> turns a list of strings back into one string.</p>
<pre><code class="language-python">sentence = "small brown dog"
words = sentence.split()        # ["small", "brown", "dog"]
combined = "-".join(words)      # "small-brown-dog"
</code></pre>

<hr>

<h2>20. Building Strings Step by Step</h2>
<pre><code class="language-python">result = ""

for letter in "cat":
    result = result + letter.upper()

# result is "CAT"
</code></pre>

<hr>

<h2>21. Accumulator Variables</h2>
<pre><code class="language-python">total = 0

for number in [2, 4, 6]:
    total = total + number

# total is 12
</code></pre>

<hr>

<h2>22. Try/Except</h2>
<pre><code class="language-python">text = "42"

try:
    number = int(text)
except ValueError:
    number = 0
</code></pre>

<hr>

<h2>23. Menu-Driven Programs</h2>
<p>A typical menu program includes:</p>
<ul>
  <li>A main menu</li>
  <li>Submenus</li>
  <li>Input validation for menu choices</li>
  <li>Calls to pure functions</li>
  <li>A way to return or exit</li>
</ul>
<p><em>The menu functions handle <code>input()</code> and <code>print()</code>. Pure logic functions should only receive parameters and return results.</em></p>

<hr>

<h2>24. Separation of Concerns</h2>

<table>
  <thead>
    <tr>
      <th>Program Part</th>
      <th>Responsibility</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Menu functions</strong></td>
      <td>Ask for input, show options, print results.</td>
    </tr>
    <tr>
      <td><strong>Pure logic functions</strong></td>
      <td>Process strings and return values.</td>
    </tr>
    <tr>
      <td><strong>Tests</strong></td>
      <td>Call pure functions and check returned values.</td>
    </tr>
  </tbody>
</table>

<hr>

<h2>25. Pytest Basics</h2>
<p>Pytest checks whether a function returns the expected value.</p>
<pre><code class="language-python">def test_double_number():
    result = double_number(4)
    assert result == 8

def test_make_label():
    result = make_label("pencil")
    assert result == "Item: pencil"
</code></pre>

<hr>

<h2>26. Debugging String Functions</h2>
<ul>
  <li>Does the function return instead of print?</li>
  <li>Are there extra spaces?</li>
  <li>Is capitalization exact?</li>
  <li>Are newline characters correct?</li>
  <li>Are labels spelled exactly as expected?</li>
  <li>Does the function handle empty strings?</li>
  <li>Does the function work with inputs different from the sample?</li>
</ul>

<hr>

<h2>27. Common Mistakes to Avoid</h2>
<ul>
  <li>Putting <code>input()</code> inside a pure function.</li>
  <li>Putting <code>print()</code> inside a pure function that should return.</li>
  <li>Hardcoding sample values inside a function.</li>
  <li>Calling a function from inside itself by accident.</li>
  <li>Forgetting that Python indentation controls code blocks.</li>
  <li>Indexing an empty string.</li>
  <li>Returning a tuple when the requirement asks for a formatted string.</li>
  <li>Using the wrong labels or capitalization in exact-output strings.</li>
  <li>Testing only the sample input instead of multiple cases.</li>
</ul>

<hr>

<h2>28. Final Study Checklist</h2>
<ul>
  <li>Do my pure functions use parameters instead of <code>input()</code>?</li>
  <li>Do my pure functions return values instead of printing?</li>
  <li>Did I test normal cases and edge cases?</li>
  <li>Do my returned strings match the required format exactly?</li>
  <li>Do I handle empty strings where needed?</li>
  <li>Are my menu functions separate from my logic functions?</li>
  <li>Do my tests call functions directly?</li>
  <li>Did I avoid hardcoding sample answers?</li>
  <li>Are my function names and signatures correct?</li>
  <li>Did I include clear docstrings in my own words?</li>
</ul>

<hr>

<h2>29. Key Vocabulary</h2>

<table>
  <thead>
    <tr>
      <th>Term</th>
      <th>Meaning</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Function</strong></td>
      <td>A named block of reusable code.</td>
    </tr>
    <tr>
      <td><strong>Parameter</strong></td>
      <td>A variable listed in a function definition.</td>
    </tr>
    <tr>
      <td><strong>Argument</strong></td>
      <td>A value passed into a function call.</td>
    </tr>
    <tr>
      <td><strong>Return value</strong></td>
      <td>The value sent back by a function.</td>
    </tr>
    <tr>
      <td><strong>String</strong></td>
      <td>Text data in Python.</td>
    </tr>
    <tr>
      <td><strong>Index</strong></td>
      <td>A position number inside a string or list.</td>
    </tr>
    <tr>
      <td><strong>Slice</strong></td>
      <td>A selected section of a string or list.</td>
    </tr>
    <tr>
      <td><strong>Loop</strong></td>
      <td>A structure that repeats code.</td>
    </tr>
    <tr>
      <td><strong>Conditional</strong></td>
      <td>A decision-making structure using <code>if</code>, <code>elif</code>, and <code>else</code>.</td>
    </tr>
    <tr>
      <td><strong>Accumulator</strong></td>
      <td>A variable that stores a growing result.</td>
    </tr>
    <tr>
      <td><strong>Pure function</strong></td>
      <td>A function that uses parameters and returns a result without input or print.</td>
    </tr>
  </tbody>
</table>

<hr>

<h2>30. Best Way to Study</h2>
<ol>
  <li>Pick one function at a time.</li>
  <li>Describe what it should do in English.</li>
  <li>Write down one normal test case.</li>
  <li>Write down one edge case.</li>
  <li>Code a small part.</li>
  <li>Run tests.</li>
  <li>Fix one issue at a time.</li>
</ol>
